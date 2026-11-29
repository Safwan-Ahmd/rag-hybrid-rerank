# Services and Actions

A service provides synchronous-style request and response communication between a client node and a server node. The client sends one request and waits for one response. Services are suited to short operations such as setting a parameter, resetting odometry, or asking for the current state. Service types are defined in .srv files, which contain a request part and a response part separated by three dashes. Call a service from the terminal with "ros2 service call /service_name <type> '<args>'", and list services with "ros2 service list".

An action is used for long-running tasks that need progress updates and can be cancelled, for example navigating to a point or moving a robot arm. An action has three parts: a goal sent by the client, periodic feedback from the server while the task runs, and a final result. The client can cancel the goal at any time. Action types are defined in .action files with goal, result and feedback sections.

Internally, actions are built on top of topics and services. Use "ros2 action list" to list actions and "ros2 action send_goal <action_name> <type> '<goal>'" to send a goal from the command line. Choose a topic for continuous streams, a service for quick request/response, and an action for long tasks with feedback.
