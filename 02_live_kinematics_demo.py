#!/usr/bin/env python3
"""
Real-time kinematics demo with Command Line Interface (CLI) support.
This script allows users to select robot models (Mecanum, Ackermann, etc.)
and control simulation speed directly from the terminal.
"""

from __future__ import annotations
import argparse # Library used to handle terminal arguments (e.g., --speed)
import sys
import matplotlib
import matplotlib.animation
import matplotlib.pyplot as plt
import AuroraMR as amr # The core robotics library

def main() -> None:
    # --- STEP 1: CLI CONFIGURATION ---
    # parser defines what flags the user can type in the terminal
    parser = argparse.ArgumentParser(description="Live AuroraMR kinematics demos")
    
    # Allows choosing which robot model to simulate
    parser.add_argument(
        "mode",
        nargs="?",
        default="all",
        choices=("all", "two_wheel", "unicycle", "differential", "ackermann", "mecanum"),
        help="Model to play"
    )
    
    # Allows adjusting the playback speed (e.g., --speed 2.0 for double speed)
    parser.add_argument("--speed", type=float, default=1.0)
    
    # Enables logging 'teaching notes' to help students understand the physics
    parser.add_argument("--log", action="store_true")
    
    # Allows saving the simulation as an MP4 or GIF instead of just watching it
    parser.add_argument("--save", metavar="FILE")
    
    args = parser.parse_args()

    # --- STEP 2: BACKEND SETUP ---
    if args.save:
        # If saving, use 'Agg' (a non-interactive backend) so a window doesn't pop up
        matplotlib.use("Agg")

    # --- STEP 3: LOGGING LOGIC ---
    # This section manages where the teaching notes go (Terminal vs. File)
    log_opts = None
    if args.log:
        log_opts = amr.PlaybackLogOptions(
            enabled=True,
            every_n_frames=max(1, args.log_every),
            detailed_block=args.log_detailed,
            file=sys.stdout, # Sends logs to the standard output (terminal)
        )

    # --- STEP 4: EXECUTION ---
    try:
        if args.mode == "all":
            # Runs every kinematics model one after the other
            anim = amr.play_all_kinematics_live(
                playback_speed=args.speed,
                log_options=log_opts,
            )
        else:
            # Runs only the specific model chosen by the user (e.g., 'mecanum')
            anim = amr.play_motion_by_kind(
                args.mode,
                playback_speed=args.speed,
                log_options=log_opts,
            )

        # --- STEP 5: FILE SAVING ---
        if args.save and anim is not None:
            # Calculates Frames Per Second based on user-defined speed
            fps = max(1, int(round(1000 * args.speed / args.interval)))
            anim.save(args.save, fps=fps)
            print(f"Saved to {args.save}")

    finally:
        plt.close("all") # Cleanup: close all Matplotlib windows

if __name__ == "__main__":
    main()
