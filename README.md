# Hexapod ROS2 Autonomy

This repository contains a ROS2-based autonomous operation stack for the Freenove Big Hexapod Robot Kit on Raspberry Pi.

Primary goals:
- Start ROS2 routines automatically at boot.
- Stand up on startup.
- Relax when shutting down.
- Extend to random patrol + obstacle/drop avoidance.

## Current implementation

- ROS2 workspace: `ros2_ws/`
- Bringup package: `ros2_ws/src/hexapod_autonomy`
- Runtime node: `startup_routine` (Python, `rclpy`)
- Container runtime: `docker/`

Python is used first for ROS2 reliability on Raspberry Pi hardware.
Rust is planned for autonomy modules once interfaces stabilize.

## Run on Raspberry Pi with Docker

1. Install Docker on the Pi.

```bash
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER
newgrp docker
```

2. Build and run the autonomy container.

```bash
cd ~/hexapod-ros/docker
docker compose -f docker-compose.pi.yml up -d --build
```

3. Verify logs.

```bash
docker logs -f hexapod-autonomy
```

4. Stop the runtime.

```bash
cd ~/hexapod-ros/docker
docker compose -f docker-compose.pi.yml down
```

Status output topic:
- `hexapod/status` (`std_msgs/String`)

## Auto start on Pi boot (systemd -> docker compose)

The included service file assumes the repository is at `/home/pi/hexapod-ros`.

```bash
sudo cp docker/systemd/hexapod-autonomy.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable hexapod-autonomy
sudo systemctl start hexapod-autonomy
```

Check service status:

```bash
systemctl status hexapod-autonomy
```

## Mac development workflow

Develop and commit on macOS, then pull on the Pi and rebuild:

```bash
cd ~/hexapod-ros
git pull
cd docker
docker compose -f docker-compose.pi.yml up -d --build
```

## Requirements and planning docs

- Requirements: `documentation/Volere.md`
- Bootstrap and implementation path: `documentation/ros2_bootstrap.md`
- Docker runtime details: `docker/README.md`
