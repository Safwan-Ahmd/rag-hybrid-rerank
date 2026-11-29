# Debugging Tools, rosbag2 and Domain ID

rosbag2 records and replays topic data. Record all topics with "ros2 bag record -a" or chosen topics with "ros2 bag record /scan /odom". Replay with "ros2 bag play <bag_folder>", and inspect a bag with "ros2 bag info <bag_folder>". rosbag2 supports SQLite3 and MCAP storage formats. Bags are used to reproduce bugs and to test algorithms on real sensor data without hardware.

RViz2 is the 3D visualisation tool for sensor data, robot models, maps and transforms. Start it with "ros2 run rviz2 rviz2". rqt provides plugin-based GUI tools, and rqt_graph shows the node and topic connection graph. "ros2 doctor" checks the setup for common problems.

The ROS_DOMAIN_ID environment variable separates groups of ROS 2 nodes on the same network. Nodes with different domain IDs do not discover each other. The default is 0, and values from 0 to 101 are generally safe to use. In a shared lab, each student should pick a different domain ID to avoid interference, for example "export ROS_DOMAIN_ID=23".

Simulation is commonly done with Gazebo through the ros_gz bridge packages, and use_sim_time set to true makes nodes follow the simulated clock published on the /clock topic.
