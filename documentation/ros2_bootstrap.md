# ROS2 Bootstrap Plan

## Why Python first

For ROS2 on Raspberry Pi, `rclpy` is the most stable path for initial bringup and hardware control.
Rust in ROS2 (`rclrs`) is viable but less mature and usually used after interfaces and behavior are stable.

## Runtime model (Docker on Pi)

1. `systemd` starts Docker Compose service at boot.
2. Compose starts `hexapod-autonomy` container.
3. Container runs `startup_routine` ROS2 node.
4. On startup, stand-up sequence is commanded.
5. While running, heartbeat/status is published.
6. On shutdown, relax sequence is commanded.

## Container dependency bundle

Base image:
- ROS2 (`ros:humble-ros-base`)

Python/system dependencies included in image:
- `python3-colcon-common-extensions`
- `python3-numpy`
- `python3-gpiozero`
- `python3-smbus`
- `python3-spidev`
- `i2c-tools`
- `libgpiod2`
- `mpu6050-raspberrypi` (pip)
- `rpi-ws281x` (pip)

Compose runtime passes through:
- `/dev/i2c-1`
- `/dev/gpiomem`
- `/dev/spidev0.0`
- `/dev/spidev0.1`

## Rust adoption path

1. Keep ROS graph and hardware drivers in Python initially.
2. Move autonomy logic (path planner, behavior policies) into Rust libraries.
3. Integrate Rust ROS2 nodes when target ROS2 distro and hardware stack are confirmed stable with `rclrs`.

## Next TODOs

- Implement servo driver node (publisher/service API).
- Add perception node for person/animal detection.
- Add edge/drop detection from depth or downward sensors.
- Add random walk behavior when no target is detected.
