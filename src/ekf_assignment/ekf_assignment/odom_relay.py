import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry

class OdomRelay(Node):
    def __init__(self):
        super().__init__('odom_relay')
        # Listen to the raw Gazebo odometry
        self.subscription = self.create_subscription(
            Odometry,
            '/odom',
            self.listener_callback,
            10)
        # Publish the "fixed" odometry for the EKF
        self.publisher_ = self.create_publisher(Odometry, '/odom_ekf', 10)

    def listener_callback(self, msg):
        # In ROS 2 Python, message arrays are tuples, so we convert to a list to edit them
        twist_cov = list(msg.twist.covariance)
        
        # --- INJECT NON-ZERO COVARIANCE ---
        # 0.001 means "Trust this sensor a lot, but it isn't perfect"
        twist_cov[0]  = 0.001  # X-Velocity (vx)
        twist_cov[7]  = 0.001  # Y-Velocity (vy)
        twist_cov[35] = 0.001  # Yaw-Velocity (vyaw)
        
        # Put the fixed array back into the message
        msg.twist.covariance = twist_cov
        
        # Publish it to the EKF!
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = OdomRelay()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
