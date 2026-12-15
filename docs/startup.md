# How to start it and move it

## Before powering on

- For the first tests, put the robot on a stand with all four legs in the air.
- Keep the battery and its cable away from the legs.
- The red `SWITCH on/off` wire goes on pin 4 of the Pi (see [wiring](hardware.md)).
- If the Pi boots with the network cable plugged in and the cable is then removed, it stops answering over wifi. Boot it without the cable.

When the battery is connected, the Pi and the controller board start, and the robot stands up by itself.

## With the PS3 controller

In a terminal on the Pi:

```
source /opt/ros/melodic/setup.bash
source ~/yellow_robot/OpenQuad_V2/yellow_ros/devel/setup.bash
sudo sixad --start
```

Press the PS button on the controller and wait for it to connect. In a second terminal, after the same two `source` lines:

```
roslaunch mini_ros spot_real.launch
```

- The controller is paired with the Belkin Bluetooth adapter. With that adapter, the `hciattach` command from my 2020 notes is not needed.
- If the adapter changes, pair again: controller plugged into the Pi by USB, then `sudo ~/sixpair/sixpair`.
- The controller cannot be used over the cable: buttons and axes are numbered differently than over Bluetooth.

## Without a controller

A launch file starts only the link to the Teensy and the robot node:

```
roslaunch mini_ros spot_no_joy.launch
```

That leaves the robot standing. To walk forward at 30 % for 10 seconds and then stop:

```
timeout -s INT 10 rostopic pub -r 20 /mini_cmd mini_ros/MiniCmd "{motion: Go, movement: Stepping, x_velocity: 0.3}"
timeout -s INT 3 rostopic pub -r 20 /mini_cmd mini_ros/MiniCmd "{motion: Stop, movement: Stepping}"
```

**Always send the stop command.** If the walk command is simply cut off, the robot keeps walking. Without a controller there is no emergency button: the real stop is unplugging the battery.

[`tools/pi/walk.py`](https://github.com/jlamperez/yellow_robot/tree/master/tools/pi) does the same in one command, always ends with the stop, and logs every joint angle:

```
python2 walk.py 0.3 0 10 forward.txt
```

## Trying a calibration change without flashing

`spot_no_joy_offsets.launch` makes the robot node publish to `spot/joints_raw`. [`tools/pi/joint_offsets.py`](https://github.com/jlamperez/yellow_robot/tree/master/tools/pi) relays it to `spot/joints`, adding the offset in degrees set for each joint in its `OFFSETS` table:

```
roslaunch mini_ros spot_no_joy_offsets.launch
python2 joint_offsets.py
```

Edit the table, restart `joint_offsets.py`, look at the leg. When a value is right, fold it into the Teensy table in `main.cpp`, flash, and set it back to 0.

`tools/pi/pose.py <shoulder> <elbow> <knee>` stops the robot node and moves all four legs slowly to one pose, for checking joints on the stand.

## Shutting down

```
sudo shutdown -h now
```

Wait until the Pi stops answering before unplugging the battery. Shutdown takes more than a minute; which service delays it is still to be found.

## Where each thing is adjusted

| What | File |
|---|---|
| Leg dimensions, height, `com_offset`, step parameters | `mini_ros/config/spot_params.yaml` |
| Controller sensitivity | `mini_ros/config/joy_params.yaml` |
| Controller axes and buttons | `mini_ros/launch/spot_real.launch` |
| Servo calibration | `spot_real/Control/Teensy/SpotMiniMini/src/main.cpp` (the Teensy must be reflashed) |

The `.yaml` files are read at launch, so editing them and launching again is enough.
