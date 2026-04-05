import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu

class ImuRelay(Node):
    def __init__(self):
        super().__init__('imu_relay')
        # Subscribing to the raw Gazebo topic
        # ('/imu' is the topic name output by ros_gz_bridge!)
        self.subscription = self.create_subscription(Imu, '/imu/data', self.listener_callback, 10)
        
        # Publishing the fixed data for the EKF
        self.publisher_ = self.create_publisher(Imu, '/imu/data_ekf', 10)

    def listener_callback(self, msg):
        
        # Inject Angular Velocity Covariance (Variance = 0.01^2 = 0.0001)
        msg.angular_velocity_covariance[0] = 0.0001
        msg.angular_velocity_covariance[4] = 0.0001
        msg.angular_velocity_covariance[8] = 0.0001

        # Inject Linear Acceleration Covariance (Variance = 0.05^2 = 0.0025)
        msg.linear_acceleration_covariance[0] = 0.0025
        msg.linear_acceleration_covariance[4] = 0.0025
        msg.linear_acceleration_covariance[8] = 0.0025
        
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = ImuRelay()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
