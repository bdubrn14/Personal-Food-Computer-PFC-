# OpenAg Device Software
Software for running controlled grow environments on embedded linux devices such Raspberry Pi and Beaglebone. 

## Modernization preview (Python 3.12, Django 5.2 LTS)

**Local simulation only.** This branch retains the 2019 source, component profiles, recipes,
data schemas and local dashboard/API, but disables the retired OpenAg cloud workflow,
host networking, automatic OS upgrades and physical I/O. It is not a firmware release.
Do not use it to energize lights, heaters, pumps or dosing equipment.

### Quick start (Linux or macOS, Python 3.12)

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
export STORAGE_LOCATION="$PWD/.pfc-local"
.venv/bin/python manage.py migrate
.venv/bin/python manage.py createsuperuser
./simulate.sh
```

Open http://127.0.0.1:8000/accounts/login/ and sign in with the local account.
The launcher generates and persists a random secret; it binds only to loopback.
For the PFC3 v0.4.0 profile, before starting the app, run:

```sh
mkdir -p .pfc-local/config
printf 'pfc3-v0.4.0\n' > .pfc-local/config/device.txt
```

The default profile is unspecified. Other profiles are in [data/devices](data/devices/).
Use `./simulate.sh --port 8001` for a different local port. PFC3's legacy simulated
peripheral fixtures may still log unsupported mock I2C commands; a NORMAL coordinator
is not evidence that every peripheral or a real grow cycle is functioning.

### Tests and changes

```sh
.venv/bin/python -m pip install -r requirements-dev.txt
./test.sh tests/test_modernization.py device/utilities/tests/test_accessors.py device/utilities/tests/test_bitwise.py device/utilities/tests/test_functiontools.py device/utilities/tests/test_maths.py device/controllers/modules/pid/tests/test_pid.py -q
```

The legacy installer is intentionally disabled. Older documentation below is kept for
historical/reference use only; do not follow its system modification or cloud setup steps.
The original database migration is preserved, with a second migration to Django's native
JSONField. Before migrating any existing data, back up the original DB and use a copy in
an isolated storage directory. No real-world data/hardware has been upgraded or tested.
The dashboard assets are bundled locally (Bootstrap 5, jQuery 3, Font Awesome 6); their
licenses accompany them. The major Python dependencies were refreshed and legacy cloud
paths retained for reference only. A safe production hardware bring-up requires separate
electrical and driver verification and an independently reviewed fail-safe design.

**Construction references:** [Bryan’s PFC EDU v4 mechanical/electrical hardware archive](https://github.com/bdubrn14/openag-mechanical-prj-pfc-edu-v4.0-drawings-pdf-pfc-edu_assembly.PDF).
Drawings are separate from device software and do not establish hardware compatibility.

## Overview (historical source documentation)
This software is designed to be used on any embedded linux devices. 
It currently supports the Beaglebone, Raspberry Pi, and Standalone Linux-machines with a usb-to-i2c dongle.
It can easily be adaped to a new platform such as a Dragonboard 410C or an Orange Pi.
The two main parts of the code base are the device threads and on-device app. 
The device threads coordinate recipes, control loops, and peripheral (sensor/actuator) interactions. 
The on-device django-based app coordinates the interactions with the on-device database and hosts a local device UI and API. 
There is also an MQTT-based IoT manager for communication with the OpenAg cloud service.

## Introductory Videos
1. [Introduction](https://www.youtube.com/watch?v=RByKZJ7bDx8&list=PL7dmhIGxrpXE0EEOFxz7wbVOLJXYAMqE0&index=1)
2. [Getting Started](https://www.youtube.com/watch?v=M3rPBoFnRuo&list=PL7dmhIGxrpXE0EEOFxz7wbVOLJXYAMqE0&index=2)
3. [Architecture Overview](https://www.youtube.com/watch?v=tYYAANnXESI&list=PL7dmhIGxrpXE0EEOFxz7wbVOLJXYAMqE0&index=3) 
4. [Device Overview](https://www.youtube.com/watch?v=lotOETQ6RsQ&list=PL7dmhIGxrpXE0EEOFxz7wbVOLJXYAMqE0&index=4)
5. [App Overview](https://www.youtube.com/watch?v=2YWZdtC_ApQ&list=PL7dmhIGxrpXE0EEOFxz7wbVOLJXYAMqE0&index=5)
6. [Data Overview](https://www.youtube.com/watch?v=DeByYZ-9yeI&list=PL7dmhIGxrpXE0EEOFxz7wbVOLJXYAMqE0&index=6)
7. [Scripts Overview](https://www.youtube.com/watch?v=glc1fmoQOr4&list=PL7dmhIGxrpXE0EEOFxz7wbVOLJXYAMqE0&index=7)
8. [Tests, Type Checks, Coding Conventions](https://www.youtube.com/watch?v=USms_7X83aE&list=PL7dmhIGxrpXE0EEOFxz7wbVOLJXYAMqE0&index=8)

## Installation Instructions
 - [Raspberry Pi 3 Production](docs/install/install_raspberry_pi_3_production.md)
 - [Raspberry Pi 3 Development](docs/install/install_raspberry_pi_3_development.md)
 - [Raspberry Pi 3 Source](docs/install/install_raspberry_pi_3_source.md)
 - [Beaglebone Black Wireless Production](docs/install/install_beaglebone_black_wireless_production.md)
 - [Beaglebone Black Wireless Development](docs/install/install_beaglebone_black_wireless_development.md)
 - [Beaglebone Black Wireless Source](docs/install/install_beaglebone_black_wireless_source.md)
 - [Linux Machine (e.g. Ubuntu Laptop or Fanless PC)](docs/install/install_linux_machine.md)

## Image Creation Instructions
 - [Create Image for Raspberry Pi 3](docs/install/create_raspberry_pi_3_image.md)
 - [Create Image for Beaglebone Black Wireless](docs/install/create_beaglebone_black_wireless_image.md)

## Contributing Instructions
See [Contributing](docs/contributing.md) for links to our forum and wiki.

## Design Documents
 - [Code Structure Diagram](docs/code_structure.png)
 - [System Architecture Diagram](docs/iot_architecture.jpg)
 - [Light Control](docs/light/overview.md)

## Development
See [USB to I2C communication cable](docs/usb_i2c_cable/USB-I2C.md) for I2C development notes.


