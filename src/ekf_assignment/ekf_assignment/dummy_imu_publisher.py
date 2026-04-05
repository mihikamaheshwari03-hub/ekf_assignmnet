import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
import random

class DummyImuPublisher(Node):
    def __init__(self):
        super().__init__('dummy_imu_publisher')
        self.publisher_ = self.create_publisher(Imu, '/imu/data', 10)
        # Publish at 100 Hz (0.01 seconds)
        self.timer = self.create_timer(0.01, self.timer_callback)

    def timer_callback(self):
        msg = Imu()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'base_link' # IMU is attached to the robot

        # 1. Angular Velocity (True value is 0.0 rad/s)
        # Noise std dev = 0.01 rad/s
        msg.angular_velocity.x = random.gauss(0.0, 0.01)
        msg.angular_velocity.y = random.gauss(0.0, 0.01)
        msg.angular_velocity.z = random.gauss(0.0, 0.01)
        
        # Angular Velocity Covariance (3x3 matrix -> flattened to 9 elements)
        # Variance = sigma^2 = 0.01^2 = 0.0001
        msg.angular_velocity_covariance[0] = 0.0001 # x variance
        msg.angular_velocity_covariance[4] = 0.0001 # y variance
        msg.angular_velocity_covariance[8] = 0.0001 # z variance

        # 2. Linear Acceleration (True value is 9.81 m/s^2 on Z-axis, 0 on X and Y)
        # Noise std dev = 0.05 m/s^2
        msg.linear_acceleration.x = random.gauss(0.0, 0.05)
        msg.linear_acceleration.y = random.gauss(0.0, 0.05)
        msg.linear_acceleration.z = 9.81 + random.gauss(0.0, 0.05)
        
        # Linear Acceleration Covariance (3x3 matrix -> flattened to 9 elements)
        # Variance = sigma^2 = 0.05^2 = 0.0025
        msg.linear_acceleration_covariance[0] = 0.0025 # x variance
        msg.linear_acceleration_covariance[4] = 0.0025 # y variance
        msg.linear_acceleration_covariance[8] = 0.0025 # z variance

        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = DummyImuPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
