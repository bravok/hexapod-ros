# Docker Runtime (Raspberry Pi)

This folder contains the containerized runtime for ROS2 hexapod autonomy.

## Files

- `Dockerfile`: ROS2 image + Python/hardware dependencies.
- `docker-compose.pi.yml`: runtime settings for Raspberry Pi hardware.
- `entrypoint.sh`: sources ROS2 and workspace before launch.
- `systemd/hexapod-autonomy.service`: boot service template.

## Run on Pi

```bash
cd ~/hexapod-ros/docker
docker compose -f docker-compose.pi.yml up -d --build
docker logs -f hexapod-autonomy
```

## Stop

```bash
cd ~/hexapod-ros/docker
docker compose -f docker-compose.pi.yml down
```
