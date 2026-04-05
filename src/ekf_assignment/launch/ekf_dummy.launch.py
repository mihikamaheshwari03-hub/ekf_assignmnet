from launch import LaunchDescription
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_dir = get_package_share_directory('ekf_assignment')
    config_file = os.path.join(pkg_dir, 'config', 'ekf_dummy.yaml')

    return LaunchDescription([
        Node(
            package='ekf_assignment',
            executable='dummy_odom_publisher',
            name='dummy_odom_publisher'
        ),
        # NEW: Launch the IMU publisher
        Node(
            package='ekf_assignment',
            executable='dummy_imu_publisher',
            name='dummy_imu_publisher'
        ),
        Node(
            package='robot_localization',
            executable='ekf_node',
            name='ekf_filter_node',
            output='screen',
            parameters=[config_file]
        ),
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='static_tf_pub',
            arguments=['0', '0', '0', '0', '0', '0', 'map', 'odom']
        )
    ])