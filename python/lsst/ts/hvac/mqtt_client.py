# This file is part of ts_hvac.
#
# Developed for the Vera C. Rubin Observatory Telescope and Site Systems.
# This product includes software developed by the LSST Project
# (https://www.lsst.org).
# See the COPYRIGHT file at the top-level directory of this distribution
# for details of code ownership.
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

__all__ = ["MqttClient"]

import asyncio
import logging
import threading
import typing

import paho.mqtt.client as mqtt
from paho.mqtt.enums import CallbackAPIVersion

from .base_mqtt_client import BaseMqttClient

LSST_GENERAL_TOPIC = "LSST/#"

# Time to wait for the message event [sec].
MESSAGE_EVENT_TIMEOUT = 10

# Delay between reconnect attempts [sec].
RECONNECT_DELAY = 1

# Maximum number of reconnect attempts before giving up.
MAX_NUM_RECONNECTS = 5


class MqttClient(BaseMqttClient):
    """Client class to connect to the HVAC MQTT server.

    Parameters
    ----------
    host: `str`
        The hostname of the MQTT server.
    port: `int`
        The port of the MQTT service.
    """

    def __init__(self, host: str, port: int, log: logging.Logger) -> None:
        super().__init__(log)
        self.running_loop = asyncio.get_running_loop()
        self.threading_lock = threading.Lock()
        self.host = host
        self.port = port

        self.client = mqtt.Client(
            callback_api_version=CallbackAPIVersion.VERSION2,
            clean_session=True,
            reconnect_on_failure=False,
        )
        self.client.on_connect = self.on_connect
        self.client.on_disconnect = self.on_disconnect
        self.client.on_message = self.on_message
        self.client.on_publish = self.on_publish

        self.pub_ack_events: dict[int, asyncio.Event] = dict()
        self.disconnect_event = asyncio.Event()
        self.monitor_disconnect_event_task: asyncio.Task | None = None
        self.should_monitor_disconnect_event = False
        self.message_event = asyncio.Event()
        self.monitor_message_event_task: asyncio.Task | None = None
        self.log.info("MqttClient constructed.")

    async def connect(self) -> None:
        """Connect the client to the MQTT server."""
        num_reconnects = 0

        while num_reconnects < MAX_NUM_RECONNECTS:
            num_reconnects += 1
            self.log.info(f"Trying to connect attempt {num_reconnects} out of {MAX_NUM_RECONNECTS}.")
            try:
                self.client.connect(self.host, self.port)
                self.client.loop_start()
                self.client.subscribe(LSST_GENERAL_TOPIC)

                self.disconnect_event.clear()
                self.should_monitor_disconnect_event = True
                if self.monitor_disconnect_event_task is None or self.monitor_disconnect_event_task.done():
                    self.monitor_disconnect_event_task = asyncio.create_task(self.monitor_disconnect_event())

                self.connected = True
                self.monitor_message_event_task = asyncio.create_task(self.monitor_message_event())
                self.log.info("Connected.")
                break
            except BaseException:
                if num_reconnects >= MAX_NUM_RECONNECTS:
                    self.log.exception(f"Unable to connect after {MAX_NUM_RECONNECTS} attempts. Giving up.")
                    raise

                self.log.warning(f"Connect failed. Retrying in {RECONNECT_DELAY} seconds.")
                await asyncio.sleep(RECONNECT_DELAY)

    async def monitor_disconnect_event(self) -> None:
        """Monitor unexpected disconnections and connect again if
        necessary."""
        self.log.info("Start monitoring unexpected disconnections.")
        while self.should_monitor_disconnect_event:
            await self.disconnect_event.wait()
            await self.disconnect()
            if self.should_monitor_disconnect_event:
                await self.connect()
        self.log.info("Stopped monitoring unexpected disconnections.")

    async def monitor_message_event(self) -> None:
        """Wait for the first incoming message and reconnect if it takes too
        long to arrive."""
        self.log.info("Waiting for the first message to arrive.")
        try:
            async with asyncio.timeout(MESSAGE_EVENT_TIMEOUT):
                await self.message_event.wait()
                self.log.info("First message received.")
        except TimeoutError:
            self.log.exception("Timeout waiting for the first message to arrive. Reconnecting.")
            asyncio.create_task(self.reconnect())

    async def reconnect(self) -> None:
        self.should_monitor_disconnect_event = True
        await self.disconnect_for_reconnect()
        await self.connect()

    async def disconnect(self) -> None:
        """Disconnect the client from the MQTT server."""
        self.log.info("Disconnecting.")
        self.client.loop_stop()
        self.client.disconnect()
        self.connected = False
        if not self.should_monitor_disconnect_event:
            self.disconnect_event.set()
        self.message_event.clear()
        self.log.info("Disconnected.")

    async def disconnect_for_reconnect(self) -> None:
        """Disconnect the client from the MQTT server so it can reconnect
        again."""
        self.log.info("Disconnecting for reconnect.")
        self.client.loop_stop()
        self.client.disconnect()
        self.connected = False
        self.message_event.clear()
        self.log.info("Disconnected for reconnect.")

    def on_message(self, client: mqtt.Client, userdata: typing.Any, msg: mqtt.MQTTMessage) -> None:
        """Callback for when an MQTT message arrives.

        Parameters
        ----------
        client: `mqtt.Client`
            The client instance for this callback.
        userdata:
            The private user data as set in Client() or userdata_set(). May be
            any data type according to the mqtt.Client API doc and is not set
            nor used in this class.
        msg: `mqtt.MQTTMessage`
            The MQTT message that holds the topic and payload.
        """
        self.msgs.append(msg)
        if not self.message_event.is_set():
            self.log.info("First message received.")
            self.running_loop.call_soon_threadsafe(self.message_event.set)

    def on_publish(
        self,
        client: mqtt.Client,
        userdata: typing.Any,
        mid: int,
        reason_code: mqtt.ReasonCode,
        properties: mqtt.Properties,
    ) -> None:
        """Callback for when an MQTT message is published.

        This function sets the event for the corresponding mid, if one exists.

        Parameters
        ----------
        client: `mqtt.Client`
            The client instance for this callback.
        userdata:
            The private user data as set in Client() or with user_data_set().
        mid: `int`
            The message ID that matches the mid returned from the
            corresponding publish() call. Useful for tracking which
            message was acknowledged.
        reason_code: `mqtt.ReasonCode`
            The reason code returned by the broker.
        properties: `mqtt.Properties`
            MQTT v5.0 properties returned by the broker.
        """
        with self.threading_lock:
            event = self.pub_ack_events.pop(mid, None)
        if reason_code.is_failure:
            self.running_loop.call_soon_threadsafe(
                lambda: self.log.warning(f"MQTT publish failed: {reason_code} ({reason_code.value})")
            )
        if event:
            self.running_loop.call_soon_threadsafe(event.set)

    def on_connect(
        self,
        client: mqtt.Client,
        userdata: typing.Any,
        connect_flags: mqtt.ConnectFlags,
        reason_code: mqtt.ReasonCode,
        properties: mqtt.Properties,
    ) -> None:
        """Callback for when the client connects to the MQTT broker.

        Parameters
        ----------
        client: `mqtt.Client`
            The client instance for this callback.
        userdata:
            The private user data as set in Client() or with user_data_set().
        connect_flags: `mqtt.ConnectFlags`
            Connect flags returned by the broker.
        reason_code: `mqtt.ReasonCode`
            The reason code returned by the broker.
        properties: `mqtt.Properties`
            MQTT v5.0 properties returned by the broker.
        """
        if reason_code == 0:
            self.log.info(f"Connected successfully with {connect_flags=}, {reason_code=}.")
        else:
            self.log.error(f"Connected unsuccessfully with {connect_flags=}, {reason_code=}.")

    def on_disconnect(
        self,
        client: mqtt.Client,
        userdata: typing.Any,
        disconnect_flags: mqtt.DisconnectFlags,
        reason_code: mqtt.ReasonCode,
        properties: mqtt.Properties,
    ) -> None:
        """Callback for when the client disconnects from the MQTT broker.

        Parameters
        ----------
        client: `mqtt.Client`
            The client instance for this callback.
        userdata:
            The private user data as set in Client() or with user_data_set().
        disconnect_flags: `mqtt.DisconnectFlags`
            Disconnect flags returned by the broker.
        reason_code: `mqtt.ReasonCode`
            The reason code returned by the broker.
        properties: `mqtt.Properties`
            MQTT v5.0 properties returned by the broker.
        """
        if reason_code == 0:
            self.log.info("Clean disconnect.")
            self.should_monitor_disconnect_event = False
        else:
            self.log.error(f"Disconnected with {disconnect_flags=}, {reason_code=}.")
            self.should_monitor_disconnect_event = True
            self.running_loop.call_soon_threadsafe(self.disconnect_event.set)

    async def publish_mqtt_message(
        self, topic: str, payload: str, qos: int = 1, timeout: float = 5.0
    ) -> bool:
        """Publishes the specified payload to the specified topic on the MQTT
        server.

        Parameters
        ----------
        topic: `str`
            The topic to publish to.
        payload: `str`
            The payload to publish.
        qos: `int`
            The MQTT QoS parameter to be used in sending the message:
             * 0 = at most once
             * 1 = at least once
             * 2 = exactly once
        timeout: `float`
            Time after which to return a failure, in seconds.

        Returns
        -------
        is_published: `bool`
            True if the message was published successfully.
        """
        self.log.debug(f"Sending message with {topic=!r} and {payload=!r}.")
        event = asyncio.Event()
        with self.threading_lock:
            msg_info = self.client.publish(topic=topic, payload=payload)
            mid = msg_info.mid
            self.pub_ack_events[mid] = event

        try:
            await asyncio.wait_for(event.wait(), timeout)
        except asyncio.TimeoutError:
            self.log.debug(f"Timeout while sending message with {topic=!r} and {payload=!r}.")
        finally:
            self.pub_ack_events.pop(mid, None)

        return msg_info.is_published()
