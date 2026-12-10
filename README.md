# Yellow robot

A 3D-printed, twelve-servo quadruped: an [OpenQuad V2](https://github.com/elpimous/yellow_robot) body with v4 legs, driven by the [spot_mini_mini](https://github.com/moribots/spot_mini_mini) control software on a Raspberry Pi and a Teensy.

Built in 2020, shelved when it kept tipping forward as it started to walk, and picked up again in December 2026.

<p align="center">
  <a href="https://jlamperez.github.io/yellow_robot/"><img src="docs/img/robot-on-stand-readme.jpg" alt="The robot on its test stand" width="520"></a>
</p>

**Project site, with videos and the build log: <https://jlamperez.github.io/yellow_robot/>**

## Status

As of 10 December 2026:

| | |
|---|---|
| Raspberry Pi, Teensy, servos, battery | Working |
| Standing up | Working |
| Trot gait in the air, on a stand | Working |
| Walking on the floor | Not tested yet |
| PS3 controller | Paired, not yet driven |
| pybullet simulation | 3 known URDF faults |

The [project site](https://jlamperez.github.io/yellow_robot/) has the current status and the next steps.

## Hardware

- Raspberry Pi 3 B+ (Ubuntu 18.04, ROS Melodic)
- "Spot Micro Controller" R4 carrier board by Mano Biletsky, with a Teensy
- 12 × DS3218MG servos, belt-driven knees
- 2S LiPo, 6000 mAh, with separate regulators for the servos and the electronics
- PS3 controller over Bluetooth

Parts list, leg dimensions, power and wiring are on the [hardware page](https://jlamperez.github.io/yellow_robot/hardware.html). The original bill of materials (bearings, belts, servo horns) is in [`OpenQuad_V2/README.md`](OpenQuad_V2/README.md).

## Getting started

```
git clone --recurse-submodules https://github.com/jlamperez/yellow_robot
```

The history holds STL files, images and trained policies, so the clone is about 500 MB. Add `--depth 1` on the Pi.

The software is a catkin workspace in `OpenQuad_V2/yellow_ros`, built with `catkin_make` on ROS Melodic. To power the robot on and move it, with the controller or from a terminal, follow the [startup page](https://jlamperez.github.io/yellow_robot/startup.html).

## Repository layout

| Path | Contents |
|---|---|
| `OpenQuad_V2/robot_parts/` | STL files for the body (v2) and the legs (v2 and v4) |
| `OpenQuad_V2/yellow_ros/src/mini_ros/` | ROS package: launch files, parameters, URDF, teleop and the robot interface |
| `OpenQuad_V2/yellow_ros/src/spotmicro/` | Kinematics, Bézier gait generator and gym environments |
| `OpenQuad_V2/yellow_ros/src/spot_bullet/` | pybullet simulation, training scripts and trained policies |
| `OpenQuad_V2/yellow_ros/src/spot_real/` | Teensy firmware and the Pi-side serial interface |
| `OpenQuad_V2/yellow_ros/src/yellow_neopixels/`, `yellow_oled/` | Drivers for the LED strips and the OLED screen |
| `docs/` | Source of the project site (GitHub Pages) |
| `calibration_setup.md`, `OpenQuad_V2/servos_initialization_config.md` | Servo mounting and calibration |
| `Feet_mold_for_silicon.md` | How the silicone feet are moulded |

## Roadmap

1. Floor test and PS3 driving on the current stack, then freeze it as tag `v1.0-melodic`.
2. Clean up and restructure the repository.
3. Port to ROS 2 Jazzy, with a reproducible environment and CI.
4. Port the Bézier gait and kinematics as a tested library; simulate in MuJoCo.
5. micro-ROS firmware on the Teensy and Ubuntu 24.04 on the Pi.
6. Repeat the air and floor tests on the new stack.

## Credits

- Mechanical design and the original repository: Vincent Foucault ([elpimous](https://github.com/elpimous/yellow_robot)), inspired by SpotMicroAI.
- Control software: Maurice Rahme's [spot_mini_mini](https://github.com/moribots/spot_mini_mini) (MIT).
- "Spot Micro Controller" carrier board: [Mano Biletsky](https://github.com/mano1979).
