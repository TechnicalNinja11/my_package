from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='demo_nodes_cpp',  # Pre-installed C++ talker
            executable='talker',       # Default executable name
            name='my_talker_node',
            output='screen'
        )
    ])