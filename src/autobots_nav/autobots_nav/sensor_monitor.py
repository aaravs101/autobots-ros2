"""Observe simulated LiDAR and odometry without commanding motion."""
import math

import rclpy
from nav_msgs.msg import Odometry
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan


def nearest_range(ranges, minimum, maximum):
    valid = [r for r in ranges if math.isfinite(r) and minimum <= r <= maximum]
    return min(valid) if valid else None


class SensorMonitor(Node):
    def __init__(self):
        super().__init__('sensor_monitor')
        self.scan = None
        self.odom = None
        self.create_subscription(LaserScan, 'scan', self.on_scan, qos_profile_sensor_data)
        self.create_subscription(Odometry, 'odom', self.on_odom, qos_profile_sensor_data)
        self.create_timer(1.0, self.report)

    def on_scan(self, msg):
        self.scan = (self.get_clock().now(), nearest_range(msg.ranges, msg.range_min, msg.range_max))

    def on_odom(self, msg):
        self.odom = (self.get_clock().now(), msg)

    def report(self):
        now = self.get_clock().now()
        parts = []
        for name, sample in [('scan', self.scan), ('odom', self.odom)]:
            if sample is None:
                parts.append(f'{name}: waiting')
                continue
            age = (now - sample[0]).nanoseconds / 1e9
            if age > 2.0 or age < 0.0:
                parts.append(f'{name}: stale')
            elif name == 'scan':
                value = sample[1]
                parts.append('scan: no valid ranges' if value is None else f'nearest={value:.2f} m')
            else:
                msg = sample[1]
                pos = msg.pose.pose.position
                parts.append(f'position=({pos.x:.2f}, {pos.y:.2f}) m, vx={msg.twist.twist.linear.x:.2f} m/s')
        self.get_logger().info(' | '.join(parts))


def main(args=None):
    rclpy.init(args=args)
    node = SensorMonitor()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
