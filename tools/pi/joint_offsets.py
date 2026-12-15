#!/usr/bin/env python2
"""Relay spot/joints_raw -> spot/joints, adding per-joint offsets in degrees.

Use with spot_no_joy_offsets.launch to try a calibration change by eye
without flashing the Teensy. All zero = the table flashed in main.cpp.
Once a value is right, fold it into the Teensy table and set it back to 0.
"""
import rospy
from mini_ros.msg import JointAngles

# s = shoulder, e = elbow, w = wrist (knee); fl, fr, bl, br = leg
OFFSETS = {"fls": 0.0, "frs": 0.0, "bls": 0.0, "brs": 0.0,
           "fle": 0.0, "fre": 0.0, "ble": 0.0, "bre": 0.0,
           "flw": 0.0, "frw": 0.0, "blw": 0.0, "brw": 0.0}

rospy.init_node("joint_offsets")
pub = rospy.Publisher("spot/joints", JointAngles, queue_size=1)


def relay(m):
    for joint, offset in OFFSETS.items():
        setattr(m, joint, getattr(m, joint) + offset)
    pub.publish(m)


rospy.Subscriber("spot/joints_raw", JointAngles, relay, queue_size=1)
rospy.spin()
