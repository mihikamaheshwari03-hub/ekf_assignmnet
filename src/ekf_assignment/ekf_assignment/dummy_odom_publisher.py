import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
import random
import time

class DummyOdomPublisher(Node):
    def __init__(self):
        super().__init__('dummy_odom_publisher')
        self.publisher_ = self.create_publisher(Odometry, '/odom', 10)
        # Publish at 20 Hz (0.05 seconds per timer callback)
        self.timer = self.create_timer(0.05, self.timer_callback)
        self.start_time = time.time()

    def timer_callback(self):
        msg = Odometry()
        
        # 1. std_msgs/Header header
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'odom'
        
        # 2. string child_frame_id
        msg.child_frame_id = 'base_link'

        # Calculate time elapsed for true position
        dt = time.time() - self.start_time
        true_x = 20+ 0.5 * dt
        true_y = 0.0
        
        # Add Gaussian noise (std dev = 0.05m)
        noise_x = random.gauss(0, 0.05)
        noise_y = random.gauss(0, 0.05)
        
        # 3. geometry_msgs/PoseWithCovariance pose
        msg.pose.pose.position.x = true_x + noise_x
        msg.pose.pose.position.y = true_y + noise_y
        
        # Covariance (row-major length 36)
        # Variance = sigma^2 = 0.05^2 = 0.0025
        msg.pose.covariance[0] = 0.0025  # Row 0, Col 0: x variance
        msg.pose.covariance[7] = 0.0025  # Row 1, Col 1: y variance
        
        # 4. geometry_msgs/TwistWithCovariance twist
        msg.twist.twist.linear.x = 0.5 # Constant 0.5 m/s
        
        # Since we injected NO noise into the velocity, the honest variance is 0.0
        msg.twist.covariance[0] = 0.0    # linear x variance
        msg.twist.covariance[7] = 0.0    # linear y variance
        
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = DummyOdomPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()