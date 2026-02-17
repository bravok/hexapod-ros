#!/usr/bin/env bash
set -euo pipefail

source /opt/ros/${ROS_DISTRO:-humble}/setup.bash
if [ -f /workspaces/hexapod/ros2_ws/install/setup.bash ]; then
  source /workspaces/hexapod/ros2_ws/install/setup.bash
fi

exec "$@"
