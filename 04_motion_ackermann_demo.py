#!/usr/bin/env python3
"""
Four-wheel Ackermann: Configuration and Path Visualization.
This script defines the physical constraints of a car-like robot 
and exports the movement path to a PNG file.
"""

from __future__ import annotations
import math
import os
import matplotlib.pyplot as plt
import AuroraMR as amr

# --- STEP 1: ENVIRONMENT SETUP ---
# Setting the Matplotlib backend to 'Agg' allows the script to generate 
# images without needing a monitor/display (Headless mode).
os.environ.setdefault("MPLBACKEND", "Agg")

# --- STEP 2: ROBOT PHYSICAL PARAMETERS ---
# This is crucial for Mechatronics. These values define the actual 
# size and mechanical limits of the vehicle.
params = amr.AckermannParams(
    wheelbase=0.55,          # Distance between front and rear axles (0.55m)
    track_width=0.36,        # Distance between left and right wheels (0.36m)
    max_steering_angle=0.5,  # Maximum turn angle in radians (~28.6 degrees)
    max_speed=1.0,           # Limit for linear velocity (1.0 m/s)
)

# --- STEP 3: SESSION CREATION ---
session = amr.MotionSession.create(
    amr.pose(0.0, 0.0, 0.0),      # Start at origin
    amr.KinematicsModel.ACKERMANN,# Use car-like steering geometry
    dt=0.02,                      # 20ms time resolution
    ackermann=params,             # Apply the physical limits defined above
)

# --- STEP 4: MOVEMENT COMMANDS ---
session.forward(2.0, 0.6)                    # Drive 2 meters
session.turn_left(math.radians(35), 0.8)     # Turn 35 degrees left
session.forward(1.5, 0.5)                    # Drive another 1.5 meters

# --- STEP 5: RENDERING & SAVING ---
fig, ax = plt.subplots(figsize=(8, 8))       # Create an 8x8 inch plot area

# amr.plot_motion draws the path and "dotted tire traces" showing 
# exactly where each of the four wheels traveled.
amr.plot_motion(session, ax=ax, show=False)

# Saving the result to a file in the same folder as the script
output_path = os.path.join(os.path.dirname(__file__), "motion_ackermann_demo.png")
fig.savefig(output_path, dpi=150)

print(f"Saved motion_ackermann_demo.png to {output_path}")
