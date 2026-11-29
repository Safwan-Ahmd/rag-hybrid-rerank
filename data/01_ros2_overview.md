# ROS 2 Overview

ROS 2 (Robot Operating System 2) is an open-source middleware framework for building robot software. It is not an operating system. It provides communication tools, libraries, and conventions that let separate programs, called nodes, work together as one robot application.

ROS 2 Jazzy Jalisco was released in May 2024. It is a long-term support (LTS) release supported until May 2029, and its primary target platform is Ubuntu 24.04 (Noble Numbat). Jazzy supports C++ through the rclcpp client library and Python through the rclpy client library.

Compared with ROS 1, ROS 2 removes the central ROS Master. Nodes discover each other automatically using DDS (Data Distribution Service), an industry-standard publish-subscribe middleware. ROS 2 also adds real-time friendly design, configurable Quality of Service, lifecycle nodes, security features, and support for Linux, Windows and macOS.

The default middleware implementation (RMW) in Jazzy is Fast DDS (rmw_fastrtps_cpp). Eclipse Cyclone DDS (rmw_cyclonedds_cpp) is a commonly used alternative. The implementation can be switched with the RMW_IMPLEMENTATION environment variable.
