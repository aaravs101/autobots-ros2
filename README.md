# Autobots ROS 2 Simulation — Aarav Shetty

A small ROS 2 learning workspace based on my Fall 2026 work with Georgia Tech's VIP Autonomous Systems (Autobots) team: setting up ROS 2 Jazzy and Gazebo on an Apple Silicon Mac, driving a simulated robot, and exploring LiDAR and odometry topics.

## Project provenance

This implementation was newly created in December 2026 with AI assistance to consolidate the topics I explored. It is not an archival upload of code written during the semester, and does not include the team's private source code. It has passed Python syntax and isolated logic checks; ROS/Gazebo integration has not yet been tested.

## Included nodes

- `sensor_monitor`: subscribes to `/scan` and `/odom`, reporting valid nearest LiDAR range, position, and forward velocity. Invalid and out-of-range measurements are excluded.
- `timed_drive`: opt-in, low-speed simulation exercise that publishes forward velocity for a bounded duration, then repeatedly publishes zero velocity and exits. It also sends zero on normal interruption. This node does not perform collision avoidance.

## Build

Use an Ubuntu environment with ROS 2 Jazzy, `colcon`, and the message dependencies installed. On macOS, run these commands inside your ROS container.

```bash
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
source install/setup.bash
```

Start your simulator separately and confirm that `/scan`, `/odom`, and `/cmd_vel` exist with `ros2 topic list`. Topic names can be remapped for your robot.

```bash
# Passive monitoring is the default launch behavior.
ros2 launch autobots_nav simulation_tools.launch.py

# Explicit motion exercise: use only in an open simulated environment.
ros2 launch autobots_nav simulation_tools.launch.py enable_motion:=true

# Override the exercise parameters or remap the command topic.
ros2 run autobots_nav timed_drive --ros-args -p speed:=0.1 -p duration:=2.0 -r cmd_vel:=/cmd_vel
```

The command publisher uses `geometry_msgs/msg/Twist`. Simulators configured for `TwistStamped` require a compatible adapter or controller configuration. A controller watchdog is still required: software cannot guarantee a stop if the process or transport fails. These exercises are intended for simulation, not unattended hardware operation.

## Next steps

Validate both nodes in Gazebo, record topic output, and extend the workspace toward LiDAR/depth fusion and navigation experiments. Nav2 integration, SLAM, sensor fusion, and hardware deployment are not implemented here.
