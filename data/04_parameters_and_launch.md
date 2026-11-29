# Parameters and Launch Files

Parameters are configuration values that belong to a node, such as a PID gain, a camera frame rate, or a topic name. In ROS 2 every parameter is associated with a specific node, and parameters must be declared before use with declare_parameter in the node. Parameters have types such as integer, double, string, boolean and arrays.

Command line tools: "ros2 param list" lists parameters, "ros2 param get <node> <name>" reads a value, "ros2 param set <node> <name> <value>" changes a value at runtime, and "ros2 param dump <node>" saves all parameters to YAML. A YAML file can be loaded at start-up with the --params-file option.

Launch files start and configure many nodes together. Run one with "ros2 launch <package> <launch_file>". Launch files can be written in Python, XML or YAML, and Python gives the most flexibility. In a Python launch file, a LaunchDescription is returned containing actions such as Node, IncludeLaunchDescription, DeclareLaunchArgument and TimerAction. Launch arguments let users change values like use_sim_time from the command line, for example "ros2 launch my_pkg robot.launch.py use_sim_time:=true".
