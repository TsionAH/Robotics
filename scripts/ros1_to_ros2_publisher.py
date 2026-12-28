import time
from pathlib import Path

import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy

from sensor_msgs.msg import PointCloud2, PointField

from rosbags.rosbag1 import Reader
from rosbags.typesys import Stores, get_typestore


BAG_PATH = Path.home() / "robotics_assignment/datasets/kitti/00.bag"
TOPIC = "/velodyne_points"


class Ros1BagPublisher(Node):

    def __init__(self):
        super().__init__("ros1_bag_publisher")

        qos = QoSProfile(
            depth=1,
            reliability=ReliabilityPolicy.RELIABLE
        )

        self.publisher = self.create_publisher(
            PointCloud2, TOPIC, qos
        )

    def publish_bag(self):

        typestore = get_typestore(Stores.ROS1_NOETIC)

        self.get_logger().info("Waiting for GenZ-ICP subscriber...")
        time.sleep(3)

        with Reader(BAG_PATH) as reader:

            connections = [
                c for c in reader.connections
                if c.topic == "velodyne_points"
            ]

            if not connections:
                raise RuntimeError("velodyne_points topic not found")

            count = 0

            for connection, timestamp, rawdata in reader.messages(
                connections=connections
            ):

                old_msg = typestore.deserialize_ros1(
                    rawdata, connection.msgtype
                )

                msg = PointCloud2()

                msg.header.stamp.sec = timestamp // 1_000_000_000
                msg.header.stamp.nanosec = timestamp % 1_000_000_000
                msg.header.frame_id = old_msg.header.frame_id

                msg.height = old_msg.height
                msg.width = old_msg.width

                msg.fields = [
                    PointField(
                        name=f.name,
                        offset=f.offset,
                        datatype=f.datatype,
                        count=f.count
                    )
                    for f in old_msg.fields
                ]

                msg.is_bigendian = old_msg.is_bigendian
                msg.point_step = old_msg.point_step
                msg.row_step = old_msg.row_step
                msg.data = bytes(old_msg.data)
                msg.is_dense = old_msg.is_dense

                self.publisher.publish(msg)

                count += 1

                if count % 100 == 0:
                    self.get_logger().info(
                        f"Published {count} scans"
                    )

                time.sleep(0.1)

            self.get_logger().info(
                f"Finished: {count} scans published"
            )


def main():

    rclpy.init()
    node = Ros1BagPublisher()

    try:
        node.publish_bag()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
