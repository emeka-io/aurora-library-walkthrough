#!/usr/bin/env python3
"""
Minimal live Ackermann demo: 0.5× playback speed + terminal logging.

This script demonstrates car-like steering (Ackermann) where the inner 
and outer wheels turn at different angles to prevent tire scrubbing.
"""

from __future__ import annotations

# Importing the Aurora Mobile Robotics (amr) library 
# This library handles the complex math behind vehicle kinematics
import AuroraMR as amr

if __name__ == "__main__":
    # amr.play_motion_by_kind is a high-level function that runs 
    # a pre-defined motion sequence based on a specific robot type.
    amr.play_motion_by_kind(
        "ackermann",          # Specifies car-like steering geometry (front-wheel steering)
        
        interval_ms=28,       # Refresh rate: Updates the robot's position every 28 milliseconds
        
        playback_speed=0.5,   # Runs the simulation at half-speed (useful for analyzing turns)
        
        show=True,            # Triggers a Matplotlib GUI window to visualize the motion
        
        log=True,             # Enables terminal output so we can see the data live
        
        log_every_n_frames=10,# Reduces terminal noise by only logging every 10th frame
        
        log_detailed=False,   # Keep logs simple (Speed/Angle) rather than dumping all raw data
    )
