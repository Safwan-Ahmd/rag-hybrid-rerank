# Lifecycle Nodes, Executors and Callback Groups

A lifecycle node, also called a managed node, has a defined state machine that gives predictable start-up and shut-down behaviour. The primary states are Unconfigured, Inactive, Active and Finalized. The transitions are configure, activate, deactivate, cleanup and shutdown. In the Unconfigured state the node holds no resources. In Inactive the node is configured but does not process data. In Active the node runs normally. Lifecycle nodes are used by Nav2 so that components start in a controlled order. Control them with "ros2 lifecycle set /node_name configure".

An executor decides how callbacks such as subscriptions, timers and services are run. The SingleThreadedExecutor runs one callback at a time. The MultiThreadedExecutor uses a pool of threads and can run callbacks in parallel. In rclpy, rclpy.spin(node) uses a single-threaded executor by default.

Callback groups control which callbacks may run concurrently when using a multi-threaded executor. A MutuallyExclusiveCallbackGroup allows only one of its callbacks to run at a time, and a ReentrantCallbackGroup allows its callbacks to run in parallel. A common pitfall is calling a service synchronously inside a callback in a single-threaded executor, which causes deadlock.
