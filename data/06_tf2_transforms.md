# tf2 and Coordinate Frames

Robots have many coordinate frames, such as map, odom, base_link, laser and camera_link. tf2 is the ROS 2 library that keeps track of these frames and the transforms between them over time. The frames form a tree, so each frame has exactly one parent. A transform describes the translation and rotation from one frame to another.

Dynamic transforms are published on the /tf topic and static transforms, which never change, are published on /tf_static. A node broadcasts transforms using a tf2_ros TransformBroadcaster, and another node can look up the transform between any two frames using a tf2_ros Buffer and TransformListener.

A static transform can be published from the terminal with "ros2 run tf2_ros static_transform_publisher x y z yaw pitch roll parent_frame child_frame". To visualise the frame tree, run "ros2 run tf2_tools view_frames", which generates a PDF diagram. Use "ros2 run tf2_ros tf2_echo source_frame target_frame" to print a live transform.

By convention, REP 105 defines the standard frames: map is the global fixed frame, odom is a locally smooth frame, and base_link is attached to the robot body. The transform chain is map to odom to base_link.
