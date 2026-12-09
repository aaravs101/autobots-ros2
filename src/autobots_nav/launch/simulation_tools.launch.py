from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('enable_motion', default_value='false',
                              description='Enable bounded motion in simulation.'),
        Node(package='autobots_nav', executable='sensor_monitor', output='screen'),
        Node(package='autobots_nav', executable='timed_drive', output='screen',
             condition=IfCondition(LaunchConfiguration('enable_motion'))),
    ])
