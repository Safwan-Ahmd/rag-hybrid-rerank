# Nodes and Topics

A node is a single process with one clear purpose, such as reading a camera, running a controller, or driving a motor. Large robot systems are built from many small nodes. Nodes are created with rclcpp::Node in C++ or rclpy.node.Node in Python.

Topics are named buses for streaming data using a publish-subscribe model. A publisher sends messages of a fixed type to a topic, and any number of subscribers receive them. Publishers and subscribers do not know about each other, which keeps nodes loosely coupled. Typical topic data includes sensor readings, velocity commands, and odometry.

Each topic has a message type such as std_msgs/msg/String, geometry_msgs/msg/Twist or sensor_msgs/msg/LaserScan. Message types are defined in .msg files made of typed fields.

Useful command line tools: "ros2 node list" shows running nodes, "ros2 topic list" shows active topics, "ros2 topic echo /topic_name" prints messages as they arrive, "ros2 topic info /topic_name" shows the type and number of publishers and subscribers, and "ros2 topic hz /topic_name" measures the publishing rate. Use "ros2 run <package> <executable>" to start a node.
