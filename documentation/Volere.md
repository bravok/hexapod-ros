# Environment

This solution runs on the Freenove Big Hexapod Robot Kit for Raspberry Pi.

# Business Event Use Cases

The hexapod shall run ROS2 at startup and begin its routine without requiring a manual command.

The hexapod shall stand up when it is first started.

The hexapod may relax and return to the ground when it is stopped, since the servos no longer have power.

# Implementation Constraint

The implementation should use Rust where practical, but Python is acceptable when ROS2 support or hardware integration is more reliable.

## TODO (Later)

The hexapod shall randomly walk when no people or animals are perceived.

The hexapod shall detect steps or drops from its current location and avoid them.
