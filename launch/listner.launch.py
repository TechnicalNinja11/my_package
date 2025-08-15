from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='demo_nodes_cpp',  # Pre-installed C++ listener
            executable='listener',     # Default executable name
            name='my_listener_node',
            output='screen'
        )
    ])