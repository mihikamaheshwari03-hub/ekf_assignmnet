from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'ekf_assignment'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # Include config and launch files!
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.[pxy][yma]*'))),
        (os.path.join('share', package_name, 'config'), glob(os.path.join('config', '*.yaml'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='your_email@example.com',
    description='EKF Induction Assignment',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'dummy_odom_publisher = ekf_assignment.dummy_odom_publisher:main',
            'dummy_imu_publisher = ekf_assignment.dummy_imu_publisher:main',
            'imu_relay = ekf_assignment.imu_relay:main',
            'odom_relay = ekf_assignment.odom_relay:main'

        ],
    },
)
