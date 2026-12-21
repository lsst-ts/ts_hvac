.. py:currentmodule:: lsst.ts.hvac

.. _lsst.ts.hvac.version_history:

###############
Version History
###############

.. towncrier release notes start

v0.22.0 (2026-12-19)
====================

New Features
------------

- Added a feature to detect no incoming messages on connecting to the MQTT broker and to automatically reconnect. (`SSW-3373 <https://rubinobs.atlassian.net//browse/SSW-3373>`_)
- Added a feature to detect unexpected disconnections and to automatically connect again. (`SSW-3373 <https://rubinobs.atlassian.net//browse/SSW-3373>`_)


Performance Enhancement
-----------------------

- Fixed the unit of a telemetry item of two air handling units. (`OSW-2702 <https://rubinobs.atlassian.net//browse/OSW-2702>`_)
- Ensured that random SAL topic names are used. (`OSW-2793 <https://rubinobs.atlassian.net//browse/OSW-2793>`_)
- In setup.py set local scheme to no local version. (`SSW-3097 <https://rubinobs.atlassian.net//browse/SSW-3097>`_)
- Improved log handling of the run_hvac script. (`SSW-3373 <https://rubinobs.atlassian.net//browse/SSW-3373>`_)


Other Changes and Additions
---------------------------

- Updated all Python license headers. (`OSW-2863 <https://rubinobs.atlassian.net//browse/OSW-2863>`_)
- Added pytest asyncio_default_fixture_loop_scope to pyproject.toml. (`SSW-3373 <https://rubinobs.atlassian.net//browse/SSW-3373>`_)


v0.21.3 (2026-06-25)
====================

Performance Enhancement
-----------------------

- Fixed several minor bugs. (`OSW-2550 <https://rubinobs.atlassian.net//browse/OSW-2550>`_)


v0.21.2 (2026-06-18)
====================

Performance Enhancement
-----------------------

- Added event items for HVAC command replies. (`OSW-2230 <https://rubinobs.atlassian.net//browse/OSW-2230>`_)


v0.21.1 (2026-04-27)
====================

Bug Fixes
---------

- Fixed handling of VEC_03 and VEC_04 telemetry. (`OSW-2228 <https://rubinobs.atlassian.net//browse/OSW-2228>`_)


v0.21.0 (2026-03-27)
====================

New Features
------------

- Renamed HVAC devices. (`OSW-1895 <https://rubinobs.atlassian.net//browse/OSW-1895>`_)


v0.20.0 (2026-01-20)
====================

Bug Fixes
---------

- Restored Dynalene events. (`OSW-1232 <https://rubinobs.atlassian.net//browse/OSW-1232>`_)


Performance Enhancement
-----------------------

- Improved TICKscripts slack messages. (`OSW-1396 <https://rubinobs.atlassian.net//browse/OSW-1396>`_)
- Avoided superfluous warning messages. (`OSW-1500 <https://rubinobs.atlassian.net//browse/OSW-1500>`_)
- Added new telemetry and updated enums. (`OSW-1703 <https://rubinobs.atlassian.net//browse/OSW-1703>`_)


Other Changes and Additions
---------------------------

- Fixed the documentation build. (`OSW-1703 <https://rubinobs.atlassian.net//browse/OSW-1703>`_)


v0.19.2 (2025-10-17)
====================

New Features
------------

- Added a script to generate TICKscripts for Chronograph alerts. (`OSW-1222 <https://rubinobs.atlassian.net//browse/OSW-1222>`_)


Bug Fixes
---------

- Fixed handling of most Dynalene events. (`OSW-1222 <https://rubinobs.atlassian.net//browse/OSW-1222>`_)
- Made sure that all non-configure events are sent as well. (`OSW-1222 <https://rubinobs.atlassian.net//browse/OSW-1222>`_)


Performance Enhancement
-----------------------

- Switched from black, flake8 and isort to ruff. (`OSW-1222 <https://rubinobs.atlassian.net//browse/OSW-1222>`_)


v0.19.1 (2025-10-09)
====================

Performance Enhancement
-----------------------

- Updated ts-conda-build dependency version and conda build string. (`OSW-1207 <https://rubinobs.atlassian.net//browse/OSW-1207>`_)


v0.19.0 (2025-09-16)
====================

New Features
------------

- Added new telemetry, event and command topics. (`OSW-912 <https://rubinobs.atlassian.net//browse/OSW-912>`_)


Performance Enhancement
-----------------------

- Rewrote MQTT info reader. (`OSW-912 <https://rubinobs.atlassian.net//browse/OSW-912>`_)


v0.18.1 (2025-08-12)
====================

Performance Enhancement
-----------------------

- Lowered log message level. (`OSW-857 <https://rubinobs.atlassian.net//browse/OSW-857>`_)


v0.18.0 (2025-08-08)
====================

New Features
------------

- Added new commands, events and telemetry. (`OSW-823 <https://rubinobs.atlassian.net//browse/OSW-823>`_)


v0.17.10 (2025-07-23)
=====================

New Features
------------

- Wait for confirmation that the message was published. (`OSW-712 <https://rubinobs.atlassian.net//browse/OSW-712>`_)


v0.17.9 (2025-07-10)
====================

Performance Enhancement
-----------------------

- Added unit test to test ts_xml config command arguments. (`OSW-598 <https://rubinobs.atlassian.net//browse/OSW-598>`_)
- Log at info level which commands are sent with which payload. (`OSW-673 <https://rubinobs.atlassian.net//browse/OSW-673>`_)


v0.17.8 (2025-06-06)
====================

Bug Fixes
---------

- Prevented publication of duplicate configuration events. (`DM-50772 <https://rubinobs.atlassian.net//browse/DM-50772>`_)
- Hot fix for unknown configuration event items. (`OSW-515 <https://rubinobs.atlassian.net//browse/OSW-515>`_)


Other Changes and Additions
---------------------------

- Find a better name for external and ambient temperature topic parameter used in HVAC_lowerAHU0XP05 topics. (`DM-49940 <https://rubinobs.atlassian.net//browse/DM-49940>`_)


v0.17.7 (2025-04-24)
====================

New Features
------------

- Switched to towncrier. (`DM-46835 <https://rubinobs.atlassian.net//browse/DM-46835>`_)


Bug Fixes
---------

- Fixed package version module generation. (`DM-46835 <https://rubinobs.atlassian.net//browse/DM-46835>`_)
- Made sure that events are only sent if the data has changed. (`DM-46835 <https://rubinobs.atlassian.net//browse/DM-46835>`_)


Performance Enhancement
-----------------------

- Suppressed Kafka log messages. (`DM-46835 <https://rubinobs.atlassian.net//browse/DM-46835>`_)


API Removal or Deprecation
--------------------------

- Removed backward compatibility with XML 22.1. (`DM-46835 <https://rubinobs.atlassian.net//browse/DM-46835>`_)


v0.17.6
=======

* Remove ts_idl dependency from conda recipe and add ts_xml.

Requires:

* ts_salobj 8
* ts_utils
* ts_xml 23.1

v0.17.5
=======

* Add white room and clean room glycolSensor fields.

Requires:

* ts_salobj 8
* ts_utils
* ts_xml 23.1

v0.17.4
=======

* Add glycol sensor telemetry.

Requires:

* ts_salobj 8
* ts_utils
* ts_xml 22.2

v0.17.3
=======

* Work around unknown topics.
* Add support for Chiller04 and modified Dynalene alarms.

Requires:

* ts_salobj 8
* ts_utils
* ts_xml 22.2

v0.17.2
=======

* Handle unexpected telemetry.

Requires:

* ts_salobj 7
* ts_idl 4.6
* ts_utils
* ts_xml 22.1

v0.17.1
=======

* Use the new AlmaLinux 9 Niagara host.

Requires:

* ts_salobj 7
* ts_idl 4.6
* ts_utils
* ts_xml 22.1

v0.17.0
=======

* Add OperatingMode and UnitState enums.
* Translate all Spanish to English.
* Stop computing means for float values.
* Enable sending of commands.
* Set log level to DEBUG for local testing.
* Improve logging.

Requires:

* ts_salobj 7
* ts_idl 4.6
* ts_utils
* ts_xml 22.1

v0.16.0
=======

* Update the Jira URL in index.rst.
* Fix the conda recipe.
* Add a unit test for the MqttClient class.
* Add glycol sensor telemetry.

Requires:

* ts_salobj 7
* ts_idl 4.6
* ts_utils
* IDL files for HVAC from ts_xml 20.4

v0.15.1
=======

* Update the version of ts-conda-build to 0.4 in the conda recipe.

Requires:

* ts_salobj 7
* ts_idl 4.6
* ts_utils
* IDL files for HVAC from ts_xml 20.0

v0.15.0
=======

* Switch from ts_idl to ts_xml.
* Extract BaseMqttClient interface.
* Make sure to disconnect when going to FAULT state.

Requires:

* ts_salobj 7
* ts_idl 4.6
* ts_utils
* IDL files for HVAC from ts_xml 20.0

v0.14.0
=======

* Add HVAC events.

Requires:

* ts_salobj 7
* ts_idl 4.6
* ts_utils
* IDL files for HVAC from ts_xml 20.0

v0.13.2
=======

* Remove XML 16 overrides.

Requires:

* ts_salobj 7
* ts_idl 4.6
* ts_utils
* IDL files for HVAC from ts_xml 19.0

v0.13.1
=======

* Move non-XML dicts to this project.

Requires:

* ts_salobj 7
* ts_idl 4.6
* ts_utils
* IDL files for HVAC from ts_xml 19.0

v0.13.0
=======

* Remove XML files that get generated.
* Add Dynalene commands and related events.

Requires:

* ts_salobj 7
* ts_idl 4.6
* ts_utils
* IDL files for HVAC from ts_xml 19.0

v0.12.0
=======

* Add more Dynalene events and telemetry.

Requires:

* ts_salobj 7
* ts_idl 4.4
* ts_utils 1
* IDL files for HVAC from ts_xml 18.0

v0.11.1
=======

* Fix telemetry data type.

Requires:

* ts_salobj 7.0
* ts_idl 4.4
* ts_utils 1.0
* IDL files for HVAC from ts_xml 17.0

v0.11.0
=======

* Update HVAC CSV file with topics and items.
* Adjust generation of HVAC XML files to updated CSV file.
* Adjust simulator to updated CSV file.
* Adjust CSC to updated CSV file.

Requires:

* ts_salobj 7.0
* ts_idl 4.4
* ts_utils 1.0
* IDL files for HVAC from ts_xml 17.0

v0.10.1
=======

* Use ts_pre_commit_conf.
* Modernize Jenkinsfile.
* Add workaround for unknown topics and items
* Make all SAL methods async.

Requires:

* ts_salobj 7.0
* ts_idl 4.4
* ts_utils 1.0
* IDL files for HVAC from ts_xml 16.0

v0.10.0
=======

* Add Dynalene telemetry and events.
* Convert all pressure telemetry values from bar or PSI to Pa.

Requires:

* ts_salobj 7.0
* ts_idl 4.4
* ts_utils 1.0
* IDL files for HVAC from ts_xml 16.0

v0.9.4
======

* Update pre-commit hook versions.
* Remove `pip install` step since the dependencies were added to ts-develop.

Requires:

* ts_salobj 7.0
* ts_idl 3.1
* ts_utils 1.0
* IDL files for HVAC from ts_xml 11.0

v0.9.3
======

* Clean up workarounds.
* Improve exception logging.

Requires:

* ts_salobj 7.0
* ts_idl 3.1
* ts_utils 1.0
* IDL files for HVAC from ts_xml 11.0

v0.9.2
======

* Update pre-commit dependencies.
* Capture MqttClient logs to EFD now as well.
* Add try/except to prevent the CSC from stopping processing data.
* Improve handling of payloads that cannot be decoded by JSON.

Requires:

* ts_salobj 7.0
* ts_idl 3.1
* ts_utils 1.0
* IDL files for HVAC from ts_xml 11.0

v0.9.1
======

* Switch conda test command from py.test to pytest.
* Restore pytest plugins.
* Fix error handling status telemetry containing the string 'AUTOMATICO'.

Requires:

* ts_salobj 7.0
* ts_idl 3.1
* ts_utils 1.0
* IDL files for HVAC from ts_xml 11.0

v0.9.0
======

* Sort imports with isort.
* Install new pre-commit hooks.
* Add MyPy support.

Requires:

* ts_salobj 7.0
* ts_idl 3.1
* ts_utils 1.0
* IDL files for HVAC from ts_xml 11.0

v0.8.1
======

* Handle error situations better.
* Improve endpoint implementation.
* Prepare conda recipe for builds with multiple Python versions.

Requires:

* ts_salobj 7.0
* ts_idl 3.1
* ts_utils 1.0
* IDL files for HVAC from ts_xml 11.0

v0.8.0
======

* Modernize pre-commit config versions.
* Move the data directory to within the package directory.
* Switch to pyproject.toml.
* Use entry_points instead of bin scripts.

Requires:

* ts_salobj 7.0
* ts_idl 3.1
* ts_utils 1.0
* IDL files for HVAC from ts_xml 11.0

v0.7.1
======

* Reduce excessive logging.

Requires:

* ts_salobj 7.0
* ts_idl 3.1
* ts_utils 1.0
* IDL files for HVAC from ts_xml 11.0

v0.7.0
======

* Prepare for salobj 7.

Requires:

* ts_salobj 7.0
* ts_idl 3.1
* ts_utils 1.0
* IDL files for HVAC from ts_xml 11.0

v0.6.0
======

* Replaced the use of ts_salobj functions with ts_utils functions.
* Added auto-enable capability.
* Converted the CSC to a non-configurable CSC.

Requires:

* ts_salobj 6.3
* ts_idl 3.1
* ts_utils 1.0
* IDL files for HVAC from ts_xml 9.2

v0.5.0
======

Rewrote the generation of the ts_xml XML files consolidating the commands and adding events.
Rewrote the CSC and unit tests to take into account the changes in the commands and the added events.
Removed the 'perc' prefix from command and telemetry enum items with a 'percentage' unit to accomodate better ts_xml item names.
Removed support for reading the HVAC configuration items from a JSON file.
Adopted the code to the latest version of the CSV file.
Improved the way the status transitions to and from DISABLED and ENABLED are handled.

Requires:

* ts_salobj 6.3
* ts_idl 3.1
* IDL files for HVAC from ts_xml 9.2


v0.4.0
======

Removed asynctest.
Upgraded Black to version 20.8b1.
Upgraded ts-conda-build to version 0.3.


Requires:

* ts_salobj 6.3
* ts_idl 3.1
* IDL files for HVAC from ts_xml 8.0


v0.3.0
======

Added support for reading the HVAC configuration items from a JSON file.


Requires:

* ts_salobj 6.3
* ts_idl 3.1
* IDL files for HVAC from ts_xml 8.0


v0.2.0
======

Added documentation to the project.


Requires:

* ts_salobj 6.3
* ts_idl
* IDL files for HVAC from ts_xml 7.0


v0.1.0
======

First release of the HVAC CSC.

This version already includes many useful things:

* Code that generates the ts_xml files for ts_hvac using a CSV file as input.
* A functioning HVAC CSC which can connect to the HVAC MQTT server on the summit and report telemetry based on the MQTT messages received.
* A basic simulator that produces MQTT messages with random values within the limits for each variable in the sub-systems.


Requires:

* ts_salobj 6.1
* ts_idl
* IDL files for HVAC from ts_xml 7.0
