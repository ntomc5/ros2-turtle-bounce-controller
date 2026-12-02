import random
import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose


MIN_BOUNDARY = 0.5
MAX_BOUNDARY = 10.5
LINEAR_SPEED = 2.0
ANGLE_TOLERANCE = 0.05
TIMER_PERIOD = 0.1
ANGULAR_GAIN = 3.0


class BounceController(Node): 
    def __init__(self):
        super().__init__('bounce_controller')
        self.publisher = self.create_publisher(
            Twist, '/turtle1/cmd_vel', 10
        )
        self.timer = self.create_timer(TIMER_PERIOD, self.move_turtle)
        self.subscriber = self.create_subscription(
            Pose, '/turtle1/pose', self.read_pose, 10
        )
        self.x = None
        self.y = None
        self.heading = None
        
        # Random initial heading
        self.target_heading = random.uniform(-math.pi, math.pi)
        

    def move_turtle(self):
        if self.heading is None:
            return
        message = Twist()

        # Default forward motion
        message.linear.x = LINEAR_SPEED
        message.angular.z = 0.0

        direction_x = math.cos(self.heading)
        direction_y = math.sin(self.heading)


        right_collision = self.x > MAX_BOUNDARY and direction_x > 0
        left_collision = self.x < MIN_BOUNDARY and direction_x < 0
        up_collision = self.y > MAX_BOUNDARY and direction_y > 0
        down_collision = self.y < MIN_BOUNDARY and direction_y < 0
        moving_towards_boundary = (
        right_collision or left_collision
        or up_collision or down_collision
        )

        # Calculate reflected heading
        if self.target_heading is None:
            collision = False

            # Left and right boundaries
            if right_collision or left_collision:
                direction_x = -direction_x
                collision = True

            # Top and bottom boundaries
            if up_collision or down_collision:
                direction_y = -direction_y
                collision = True

            if collision:
                self.target_heading = math.atan2(direction_y, direction_x)

        # Rotate towards the target heading
        if self.target_heading is not None:

            angle_error = self.target_heading - self.heading
            
            # Normalize the angle error to [-pi, pi]
            angle_error = math.atan2(math.sin(angle_error), math.cos(angle_error))

            if abs(angle_error) < ANGLE_TOLERANCE and not moving_towards_boundary:
                self.target_heading = None
            else:
                message.linear.x = 0.0
                message.angular.z = ANGULAR_GAIN * angle_error

        self.publisher.publish(message)

    def read_pose(self, msg):
        self.x = msg.x
        self.y = msg.y
        self.heading = msg.theta


def main():
    rclpy.init()
    node = BounceController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
if __name__ == '__main__':
    main()
    