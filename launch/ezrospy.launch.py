import os

from ament_index_python.packages import get_package_share_directory
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

from launch import LaunchDescription


def launch_gui():
    return Node(
        name="ezrospy_gui",
        package="ezrospy",
        executable="ezrospy_gui",
        output="screen",
    )

def rosboard():
    return Node(
        package="rosboard",
        executable="rosboard_node",
        name="rosboard_node",
        respawn=True,
        output="screen",
    )

def generate_launch_description():
    ld = LaunchDescription()
    ld.add_action(launch_gui())
    ld.add_action(rosboard())
    return ld
