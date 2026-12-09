"""Explicitly enabled, bounded forward-motion exercise for simulation."""
import math
import time

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node


def validate_parameters(speed, duration):
    if not math.isfinite(speed) or not 0.0 < speed <= 0.2:
        raise ValueError('speed must be finite and in (0, 0.2] m/s')
    if not math.isfinite(duration) or not 0.0 < duration <= 10.0:
        raise ValueError('duration must be finite and in (0, 10] seconds')


class TimedDrive(Node):
    def __init__(self):
        super().__init__('timed_drive')
        self.declare_parameter('speed', 0.1)
        self.declare_parameter('duration', 2.0)
        self.speed = float(self.get_parameter('speed').value)
        self.duration = float(self.get_parameter('duration').value)
        validate_parameters(self.speed, self.duration)
        self.publisher = self.create_publisher(Twist, 'cmd_vel', 10)
        self.started = None
        self.wait_started = time.monotonic()
        self.stop_count = 0
        self.done = False
        self.create_timer(0.1, self.tick)

    def tick(self):
        now = time.monotonic()
        if self.started is None:
            if self.publisher.get_subscription_count() == 0:
                if now - self.wait_started > 5.0:
                    self.get_logger().error('No command subscriber after 5 seconds; exiting.')
                    self.done = True
                return
            self.started = now
        if now - self.started < self.duration:
            msg = Twist()
            msg.linear.x = self.speed
            self.publisher.publish(msg)
        else:
            self.stop()
            self.stop_count += 1
            self.done = self.stop_count >= 10

    def stop(self):
        self.publisher.publish(Twist())


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = TimedDrive()
        while rclpy.ok() and not node.done:
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    finally:
        if node is not None:
            if rclpy.ok():
                node.stop()
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
