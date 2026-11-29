# Quality of Service (QoS)

Quality of Service profiles control how messages are delivered between publishers and subscribers. A publisher and subscriber must have compatible QoS settings to communicate. If they are incompatible, no messages are delivered and a warning is usually printed.

The main QoS policies are: Reliability, Durability, History and Depth, Deadline, Lifespan, and Liveliness.

Reliability can be RELIABLE, where delivery is guaranteed by retransmitting lost messages, or BEST_EFFORT, where messages may be dropped but latency is lower. Durability can be VOLATILE, where late-joining subscribers get no old messages, or TRANSIENT_LOCAL, where the publisher keeps the last messages and delivers them to late-joining subscribers. A transient local publisher is commonly used for maps and static data.

History can be KEEP_LAST with a depth N, which stores only the N most recent messages, or KEEP_ALL.

ROS 2 provides predefined profiles. The sensor data profile uses BEST_EFFORT reliability and a small queue, which suits high-rate sensor streams like lidar and cameras. The default profile uses RELIABLE with KEEP_LAST depth 10. A best-effort publisher cannot deliver to a reliable subscriber, because the subscriber requests a stronger guarantee than the publisher offers.
