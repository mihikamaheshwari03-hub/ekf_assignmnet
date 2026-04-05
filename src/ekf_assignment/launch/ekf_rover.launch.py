from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_dir = get_package_share_directory('ekf_assignment')
    config_file = os.path.join(pkg_dir, 'config', 'ekf_rover.yaml')

    # 2. Paths for your Gazebo Simulation
    
    gazebo_pkg_name = 'rover_gazebosim' 
    gazebo_launch_file = 'spawn_rover.launch.py'
    
    gazebo_pkg_dir = get_package_share_directory(gazebo_pkg_name)
    gazebo_launch_path = os.path.join(gazebo_pkg_dir, 'launch', gazebo_launch_file)

    return LaunchDescription([

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(gazebo_launch_path)
        ),
        # 1. Launch the IMU Relay to fix covariances
        Node(
            package='ekf_assignment',
            executable='imu_relay',
            name='imu_relay',
            parameters=[{'use_sim_time': True}]
        ),
        
        Node(
            package='ekf_assignment',
            executable='odom_relay',
            name='odom_relay',
            parameters=[{'use_sim_time': True}]
        ),
        
        # 2. Launch the robot_localization EKF node
        Node(
            package='robot_localization',
            executable='ekf_node',
            name='ekf_filter_node',
            output='screen',
            parameters=[config_file, {'use_sim_time': True}]
        )
    ])

