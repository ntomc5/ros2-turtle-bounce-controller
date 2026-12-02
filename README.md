# ROS 2 Turtle Bounce Controller

A simple ROS 2 project written in Python to explore autonomous movement in Turtlesim.

The turtle starts in a random direction, moves forward and bounces off virtual walls.

## How it works

The controller:

- Reads the turtle's position and heading from `/turtle1/pose`.
- Detects when the turtle is moving towards a wall.
- Calculates a new direction using geometric reflection.
- Rotates the turtle using proportional angular control.
- Sends movement commands to `/turtle1/cmd_vel`.

## Development environment

- Python
- ROS 2 Jazzy
- Turtlesim
- Ubuntu 24.04 (WSL2)

## Installation

With ROS 2 Jazzy, Turtlesim and colcon already installed:

```bash
source /opt/ros/jazzy/setup.bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/ntomc5/ros2-turtle-bounce-controller.git turtle_controller
cd ~/ros2_ws
colcon build --packages-select turtle_controller
```

## Running the project

Terminal 1:

```bash
source /opt/ros/jazzy/setup.bash
ros2 run turtlesim turtlesim_node
```

Terminal 2:

```bash
source /opt/ros/jazzy/setup.bash
cd ~/ros2_ws
source install/setup.bash
ros2 run turtle_controller bounce_controller
```

## Testing

The controller was manually tested with wall reflections, corner collisions and movement at small angles to the walls.

## Future improvements

- Start both nodes using a ROS 2 launch file.
- Add configurable parameters.
- Add automated tests.

## License

Apache 2.0