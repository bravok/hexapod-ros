from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    return LaunchDescription(
        [
            Node(
                package="hexapod_autonomy",
                executable="startup_routine",
                name="startup_routine",
                output="screen",
            )
        ]
    )
