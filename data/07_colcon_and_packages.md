# Workspaces, Packages and colcon

ROS 2 code is organised into packages, and packages live in a workspace. A workspace typically has a src folder for source code, and the build tool creates build, install and log folders. Packages are built with colcon, the standard ROS 2 build tool.

Build the whole workspace from its root with "colcon build". Build one package with "colcon build --packages-select my_pkg". The option "--symlink-install" links Python files and resources instead of copying them, so changes to Python code take effect without rebuilding. After building, run "source install/setup.bash" to add the workspace to the environment. The underlay is the main ROS installation sourced first, for example "source /opt/ros/jazzy/setup.bash", and the overlay is your workspace sourced on top of it.

Create a new package with "ros2 pkg create --build-type ament_python my_pkg" for Python or "--build-type ament_cmake" for C++. Every package has a package.xml file that lists metadata and dependencies. C++ packages use CMakeLists.txt, and Python packages use setup.py and setup.cfg. Dependencies are installed with rosdep, for example "rosdep install --from-paths src --ignore-src -y".
