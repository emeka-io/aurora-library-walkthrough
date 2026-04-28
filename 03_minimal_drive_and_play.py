import math
import AuroraMR as amr

# --- STEP 1: INITIALIZATION ---
# amr.pose(0, 0, 0) sets the starting coordinates: (X=0, Y=0, Heading=0)
# TWO_WHEEL specifies the robot type (like a Roomba or a simple 2-motor bot)
# dt=0.02 sets the simulation time step to 20 milliseconds (high precision)
s = amr.MotionSession.create(amr.pose(0, 0, 0), amr.KinematicsModel.TWO_WHEEL, dt=0.02)

# --- STEP 2: MOTION SEQUENCING ---
# .forward(distance, speed)
s.forward(1.0, 0.5)      # Move 1 meter forward at 0.5 m/s

# .turn_left(radians, angular_speed)
# math.pi / 4 is 45 degrees
s.turn_left(math.pi / 4, 1.0) 

s.forward(0.5, 0.5)      # Move another 0.5 meters

# math.pi / 6 is 30 degrees
s.turn_right(math.pi / 6, 1.0)

s.forward(0.5, 0.5)

# math.pi is 180 degrees (a complete U-turn)
s.turn_left(math.pi, 1.0)

s.forward(1.0, 0.5)      # Final straight run

# --- STEP 3: EXECUTION & VISUALIZATION ---
# amr.play_motion executes the recorded 'Session' (s)
# playback_speed=2.0 runs the simulation at double real-time speed
# log=True prints coordinates to the terminal as it moves
# show=True opens the Matplotlib window to draw the path
amr.play_motion(s, playback_speed=2.0, log=True, show=True)
