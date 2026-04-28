#!/usr/bin/env python3
"""
Mecanum X-config: Omnidirectional movement analysis.
This script demonstrates 'strafing' (sideways movement) and 
target-seeking (driving to a specific coordinate).
"""

from __future__ import annotations
import math
import os
import matplotlib.pyplot as plt
import AuroraMR as amr

# Using 'Agg' backend to save the image file without opening a GUI window
os.environ.setdefault("MPLBACKEND", "Agg")

# --- STEP 1: MECANUM GEOMETRY ---
# Mecanum wheels are arranged in an 'X' pattern. 
# 'half_length_y' and 'half_width_x' define the distance from the 
# robot's center to the wheel axles.
params = amr.MecanumParams(half_length_y=0.28, half_width_x=0.22, max_wheel_speed=2.5)

session = amr.MotionSession.create(
    amr.pose(0.0, 0.0, 0.0),       # Start at origin
    amr.KinematicsModel.MECANUM,   # Use omnidirectional kinematics
    dt=0.015,                      # High resolution (15ms time steps)
    mecanum=params,
)

# --- STEP 2: COMPLEX MOVEMENTS ---
session.forward(1.0, 0.7)          # Standard forward move

# .strafe_right() is unique to Mecanum/Omni wheels. 
# The robot moves 0.8m directly to its right without turning its nose.
session.strafe_right(0.8, 0.6)

session.turn_left(math.pi / 3, 1.0) # 60-degree rotation

# .mecanum_drive_wheels allows setting raw speeds for each individual wheel:
# (Front-Left, Front-Right, Rear-Left, Rear-Right)
session.mecanum_drive_wheels(0.5, -0.2, 0.0, 0.8, duration=1.0)

# --- STEP 3: AUTONOMOUS TARGET SEEKING ---
# Define a 'Goal' pose: X=1.5m, Y=0.5m, and rotated 30 degrees (pi/6)
goal = amr.pose(1.5, 0.5, math.pi / 6)

# .drive_to_pose() is an 'intelligent' command that calculates the 
# trajectory needed to reach a specific point in space.
session.drive_to_pose(
    goal, 
    linear_speed=0.6, 
    angular_speed=1.0, 
    position_tol=0.1,    # Stop when within 10cm of the goal
    angle_tol=0.12       # Stop when angle is within ~7 degrees
)

# --- STEP 4: OUTPUT ---
fig, ax = plt.subplots(figsize=(8, 8))
amr.plot_motion(session, ax=ax, show=False)
fig.savefig(os.path.join(os.path.dirname(__file__), "motion_mecanum_demo.png"), dpi=150)
print("Saved motion_mecanum_demo.png")
