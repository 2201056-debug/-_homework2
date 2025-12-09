import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class KangjunClient(Node):
    def __init__(self):
        super().__init__('KangjunClient')
        self.client = self.create_client(AddTwoInts, 'kangjun_service')

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("Service not available... waiting")

        request = AddTwoInts.Request()
        request.a = 10
        request.b = 20
        self.future = self.client.call_async(request)

def main(args=None):
    rclpy.init(args=args)
    node = KangjunClient()

    while rclpy.ok():
        rclpy.spin_once(node)
        if node.future.done():
            response = node.future.result()
            node.get_logger().info(f"Result: {response.sum}")
            break

    rclpy.shutdown()

if __name__ == '__main__':
    main()
