import signal
from enum import Enum

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Posture(str, Enum):
    STANDING = "standing"
    RELAXED = "relaxed"


class StartupRoutineNode(Node):
    def __init__(self) -> None:
        super().__init__("startup_routine")
        self._posture = Posture.RELAXED

        self.status_pub = self.create_publisher(String, "hexapod/status", 10)
        self.timer = self.create_timer(1.0, self._heartbeat)

        self.get_logger().info("Startup routine node initialized")
        self.stand_up()

    def stand_up(self) -> None:
        # TODO: Replace with real servo command publisher/service call.
        self._posture = Posture.STANDING
        self._publish_status("stand_up_complete")
        self.get_logger().info("Hexapod transitioned to STANDING posture")

    def relax(self) -> None:
        # TODO: Replace with real servo torque-off and settle sequence.
        self._posture = Posture.RELAXED
        self._publish_status("relax_complete")
        self.get_logger().info("Hexapod transitioned to RELAXED posture")

    def _heartbeat(self) -> None:
        self._publish_status(f"heartbeat:{self._posture.value}")

    def _publish_status(self, text: str) -> None:
        msg = String()
        msg.data = text
        self.status_pub.publish(msg)


def main(args=None) -> None:
    rclpy.init(args=args)
    node = StartupRoutineNode()

    def _shutdown_handler(*_args):
        node.get_logger().info("Shutdown signal received")
        node.relax()
        node.destroy_node()
        rclpy.shutdown()

    signal.signal(signal.SIGINT, _shutdown_handler)
    signal.signal(signal.SIGTERM, _shutdown_handler)

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            node.relax()
            node.destroy_node()
            rclpy.shutdown()


if __name__ == "__main__":
    main()
