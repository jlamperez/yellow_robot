# The robot: parts, electronics and wiring

![The robot on its test stand](img/robot-on-stand-side.jpg)

## Which version it is

- **Body**: OpenQuad v2 (covers, plates, platforms and handle).
- **Legs**: v4. The thigh is two halves that clamp the shin, and the feet are silicone moulded onto the tip of the shin.
- **Front and rear**: the front is the black end, with the yellow feet. The yellow cover is the rear, with the grey feet.

![Outlines of the v2 and v4 leg parts](img/leg-parts-v2-v4.jpg)

*The v2 leg parts (left) and v4 leg parts (right), drawn from the STL files in this repo. The robot has the v4 ones.*

## How it goes together

![Render of the complete robot](img/robot-render.jpg)

*The robot as designed, with every cover on: black structure, yellow covers. Rendered from the STL files in this repo. Today the real robot runs without the top, bottom and front covers.*

![Exploded view of the whole robot](img/robot-exploded.jpg)

*Body: a central tray between two side platforms, an inner and an outer plate at each end, and five covers. Each leg bolts to the plates through its hip.*

### One leg

![Exploded view of the front-left leg with part names](img/leg-exploded-labelled.jpg)

<video controls muted playsinline preload="metadata" poster="img/leg-assembly-poster.jpg">
  <source src="video/leg-assembly.mp4" type="video/mp4">
  <a href="video/leg-assembly.mp4">Video: the parts of one leg coming together</a>
</video>

Each leg has three servos, and none of them sits at the knee:

- The **hip servo** lies along the body and swings the whole leg sideways.
- The **thigh servo** sits across the hip housing; its horn bolts to the inner half of the thigh.
- The **knee servo** is inside the round housing at the top of the thigh. It turns the shin through a **timing belt** and two pulleys.

A belt that slips a tooth, or a loose pulley, shifts the knee angle without the servo noticing.

When a knee stops responding, check its cable first. The knee servo turns with the thigh, so its cable flexes at the hip every step. In December 2026 three of the four knee cables were found torn there, and were spliced with longer pieces ([log of 12–13 December](log/2026-12-13.html)).

**The servos have no mechanical end stop.** The DS3218MG turns freely past a full turn; the only limits are in software. Never turn a joint to find its end, by hand or with commands: the cables wind up inside the leg and tear.

Servo numbering, from `calibration_setup.md` and the Teensy firmware:

| Leg | Hip | Thigh | Knee |
|---|---|---|---|
| Front left | M01 · `FL_Shoulder` | M02 · `FL_Elbow` | M03 · `FL_Wrist` |
| Front right | M04 · `FR_Shoulder` | M05 · `FR_Elbow` | M06 · `FR_Wrist` |
| Back left | M07 · `BL_Shoulder` | M08 · `BL_Elbow` | M09 · `BL_Wrist` |
| Back right | M10 · `BR_Shoulder` | M11 · `BR_Elbow` | M12 · `BR_Wrist` |

What the renders leave out: screws, brass inserts, bearings and all the electronics. The belt is not a part in the repo; it is drawn from the position of the two pulleys.

The images are generated with Blender by the scripts in [`tools/exploded_view`](https://github.com/jlamperez/yellow_robot/tree/master/tools/exploded_view), which read the STL files and place every part from the robot description used by the simulation.

## Printed parts

**Body (v2)**

| Part | File | Quantity |
|---|---|---|
| Front cover | `front_cover_v2` | 1 |
| Back cover | `back_cover_v2` | 1 |
| Top cover | `top_cover_v2` | 1 |
| Bottom cover | `bottom_cover_v2` or its two halves | 1 or 2 |
| Handle | `handle_v2` | 1 |
| Front plates, inner and outer | `front_in_plate_v2`, `front_out_plate_v2` | 2 |
| Back plates, inner and outer | `back_in_plate_v2`, `back_out_plate_v2` | 2 |
| Side platforms | `plateform_left_side_v2_rescaled`, `plateform_right_side_v2_rescaled` | 2 |
| Raspberry Pi mount | `RPI4+Mano_board_plateform_v2` | 1 |

The `_rescaled` files exist because the original platform files were ten times too large.

**Legs (v4), four in total**

| Part | File | Quantity |
|---|---|---|
| Hip | `hip_v2` | 4 |
| Thigh, two halves | `R_shoulder_1-2`, `R_shoulder_2-2` | 4 + 4 |
| Thigh cover | `R_shoulder_cover` | 4 |
| Shin, two halves | `R_leg_1-2`, `R_leg_2-2` | 4 + 4 |
| Pulleys | `shoulder_pulley_for_V4`, `leg_pulley_for_V4` | 4 + 4 |
| Foot mould (tooling) | `foot_mold_for_V4_legs` | 3 pieces |

The left-leg parts are printed mirrored. This list was rebuilt from my 2020 notes and from what is on the robot; there is no print record.

## Leg dimensions

Checked on 10 December 2026 against the STL files of the v4 parts. These are the values in `mini_ros/config/spot_params.yaml`.

| Parameter | Value | What it is | Source |
|---|---|---|---|
| `shoulder_length` | 0.0585 m | Sideways distance from the hip roll axis to the plane of the shin | Measured on the meshes |
| `elbow_length` | 0.119 m | Thigh, axis to axis | Measured on the STL (119.5 mm) |
| `wrist_length` | 0.127 m | Shin, from the knee axis to the centre of the foot | 123 mm to the foot screw; the rest depends on the silicone foot |
| `hip_x` | 0.27 m | Distance between front and rear leg axes | v2 body model |
| `hip_y` | 0.078 m | Sideways distance between hip axes | v2 body model |

The shin is the only dimension with some slack (about 5 mm). It should be measured on the robot, from the knee axis to the centre of the silicone ball.

## Electronics

- Raspberry Pi 3 B+ with Ubuntu 18.04 and ROS Melodic.
- "Spot Micro Controller" board, revision R4, with a Teensy on top.
- 12 DS3218MG 270° servos (about 20 kg·cm at 6 V).
- 2-cell LiPo battery (7.4 V), 6000 mAh.
- Total weight with the battery: 3.05 kg, measured on a luggage scale. The servo regulator outputs 6.16 V.
- YEP 20A SBEC regulator for the servos.
- Matek V3.1 power distribution board, with a 5 V output for the Pi and the controller board.
- Belkin USB Bluetooth adapter, for the PS3 controller.

![Top view of the electronics](img/electronics-top-view.jpg)

*From top to bottom: the Matek board, the Raspberry Pi and the controller board with the Teensy. The servo regulator is in the foreground.*

## Power

The battery feeds two separate branches:

| Branch | Regulator | Powers |
|---|---|---|
| Servos | YEP 20A SBEC | The 12 servos, through the `SERVO POWER IN` input of the controller board |
| Electronics | Matek V3.1, 5 V output | The controller board (`5V IN` input) and the Pi (through micro-USB) |

![Servo regulator](img/sbec-yep-20a.jpg)

The SBEC output voltage is selected with a jumper: 5.0, 5.5, 6.0, 7.0 or 9.0 V. The servos take 6.8 V at most, so the jumper must be at 6.0 or lower. **Still to be confirmed** by measuring the output with a multimeter.

![Matek power distribution board](img/matek-pdb.jpg)

## Connection between the Pi and the controller board

| Raspberry Pi | Controller board | Wire |
|---|---|---|
| Pin 8 (TX) | `SERIAL RX` | Blue or green |
| Pin 10 (RX) | `SERIAL TX` | Blue or green |
| Pin 4 (5 V) | `SWITCH on/off` | Red |

- Communication is over the serial port (`/dev/ttyS0` at 500000 baud). The Teensy's USB port is only used to flash its firmware.
- There is no ground wire between the two boards: they share ground through the Matek board.
- The `SWITCH on/off` connector is meant for a power push-button. The robot has none, so the red wire to 5 V acts as a button that is always pressed, and the controller board turns on when the battery is connected.

![SWITCH and SERIAL connectors on the controller board](img/switch-serial-connectors.jpg)

![Wiring of the controller board](img/controller-board-wiring.jpg)

## Battery

| Voltage per cell | Total | What to do |
|---|---|---|
| 4.20 V | 8.4 V | Full |
| 3.8 V | 7.6 V | Storage level |
| 3.5 V | 7.0 V | Stop and recharge |
| Below 3.0 V | Below 6.0 V | Damaged, do not recharge |

- It is charged with a Turnigy E3 through the white balance connector, in the 2-cell slot. From half charge it takes 3 to 4 hours.
- On 10 December 2026 it read 3.74 V and 3.79 V per cell after six years in storage.
