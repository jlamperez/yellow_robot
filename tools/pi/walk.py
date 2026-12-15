#!/usr/bin/env python2
"""Walk for a fixed time and log the joint angles, without the controller.

Usage (on the Pi, with spot_no_joy.launch running):
    python2 walk.py <x> <y> <seconds> <log_file> [turn]

x and y are the stick values (-1..1), turn is mini_cmd.rate. Always ends
with 1.5 s of Stop, even after Ctrl-C.
"""
import sys
import time

import rospy
from mini_ros.msg import MiniCmd, JointAngles

x = float(sys.argv[1])
y = float(sys.argv[2])
duration = float(sys.argv[3])
log = open(sys.argv[4], "w")
turn = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
state = {"logging": True}


def on_joints(m):
    if state["logging"]:
        log.write("%.3f ja %.1f %.1f %.1f %.1f %.1f %.1f %.1f %.1f %.1f %.1f %.1f %.1f\n" % (
            time.time() - t0, m.fls, m.fle, m.flw, m.frs, m.fre, m.frw,
            m.bls, m.ble, m.blw, m.brs, m.bre, m.brw))


rospy.init_node("walk", anonymous=True)
pub = rospy.Publisher("mini_cmd", MiniCmd, queue_size=5)
t0 = time.time()
rospy.Subscriber("spot/joints", JointAngles, on_joints, queue_size=200)
rospy.sleep(1.5)
rate = rospy.Rate(20)


def send(motion, vx, vy, seconds):
    end = time.time() + seconds
    while time.time() < end and not rospy.is_shutdown():
        m = MiniCmd()
        m.motion = motion
        m.movement = "Stepping"
        m.x_velocity = vx
        m.y_velocity = vy
        m.rate = turn if motion == "Go" else 0.0
        pub.publish(m)
        log.write("%.3f cmd %s %.2f %.2f\n" % (time.time() - t0, motion, vx, vy))
        rate.sleep()


try:
    send("Go", x, y, duration)
finally:
    send("Stop", 0.0, 0.0, 1.5)
    state["logging"] = False
    rospy.sleep(0.2)
    log.close()
