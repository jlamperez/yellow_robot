#!/usr/bin/env python2
"""Move all four legs smoothly to one (shoulder, elbow, knee) pose, in degrees.

Usage: python2 pose.py <shoulder> <elbow> <knee> [ramp_seconds]

Stops the robot node (/spot_real) so it does not fight the pose, then
ramps from the current angles. Robot on the stand: no balance here.
Set TOPIC to spot/joints_raw when joint_offsets.py is running.
"""
import subprocess
import sys

import rospy
from mini_ros.msg import JointAngles

TOPIC = "spot/joints"
target = [float(v) for v in sys.argv[1:4]]
ramp = float(sys.argv[4]) if len(sys.argv) > 4 else 3.0

rospy.init_node("pose", anonymous=True)
try:
    m0 = rospy.wait_for_message(TOPIC, JointAngles, timeout=2)
    current = [m0.fls, m0.fle, m0.flw]
except Exception:
    current = [float(v) for v in open("last_pose.txt").read().split()]

pub = rospy.Publisher(TOPIC, JointAngles, queue_size=1)
rospy.sleep(0.5)
subprocess.call(["rosnode", "kill", "/spot_real"])
rospy.sleep(0.5)

rate = rospy.Rate(50)
steps = int(ramp * 50)
for i in range(steps + 100):
    a = min(1.0, float(i + 1) / steps)
    s, e, w = [c + (t - c) * a for c, t in zip(current, target)]
    m = JointAngles()
    m.fls = m.frs = m.bls = m.brs = s
    m.fle = m.fre = m.ble = m.bre = e
    m.flw = m.frw = m.blw = m.brw = w
    m.step_or_view = True
    pub.publish(m)
    rate.sleep()

open("last_pose.txt", "w").write("%f %f %f" % tuple(target))
print("pose %s from %s" % (target, current))
