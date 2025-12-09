import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class KangjunServer(Node):
    def __init__(self):
        super().__init__('KangjunServer')
        self.srv = self.create_service(AddTwoInts, 'kangjun_service', self.callback)
        self.get_logger().info("KangjunServer Ready")

    def callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f"Received: {request.a}, {request.b} -> {response.sum}")
        return response

def main(args=None):
    rclpy.init(args=args)
    node = KangjunServer()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
