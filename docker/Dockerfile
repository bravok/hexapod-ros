ARG ROS_DISTRO=humble
FROM ros:${ROS_DISTRO}-ros-base

SHELL ["/bin/bash", "-c"]
ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-pip \
    python3-colcon-common-extensions \
    python3-numpy \
    python3-gpiozero \
    python3-smbus \
    python3-spidev \
    i2c-tools \
    libgpiod2 \
    && rm -rf /var/lib/apt/lists/*

RUN pip3 install --no-cache-dir \
    mpu6050-raspberrypi \
    rpi-ws281x

WORKDIR /workspaces/hexapod
COPY ros2_ws/src/hexapod_autonomy /workspaces/hexapod/ros2_ws/src/hexapod_autonomy

RUN source /opt/ros/${ROS_DISTRO}/setup.bash \
    && cd /workspaces/hexapod/ros2_ws \
    && colcon build --symlink-install

COPY docker/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
CMD ["ros2", "launch", "hexapod_autonomy", "autonomous_startup.launch.py"]
