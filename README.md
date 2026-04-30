**English version:** (this file)
**Русская версия:** [README.ru.md](README.ru.md)
**中文版本:** [README.zh.md](README.zh.md)

---

# ROS2 A* Planner for Mobile Robot

## Description
The `a_star_planner` package implements a path planner using the A* algorithm for ROS2 (Humble). The node publishes the path to the `/planned_path` topic (`nav_msgs/Path` type).

## Requirements
- ROS2 Humble
- Docker (recommended) or native installation
- Python 3.10+
- Packages: `nav_msgs`, `geometry_msgs`, `rviz2`

## Installation & Build

### Method 1: Mount local folder (if you already have `~/ros2_ws/src/a_star_planner` on host)
1. Make sure the `a_star_planner` folder is inside `~/ros2_ws/src/` on your host.
2. Run the container with mount:
   ```bash
   docker run -it --name ros2_gui \
     --network host \
     --ipc=host \
     -e DISPLAY=$DISPLAY \
     -v /tmp/.X11-unix:/tmp/.X11-unix \
     -v ~/ros2_ws:/root/ros2_ws \
     osrf/ros:humble-desktop-full
   ```
3. Inside the container, build the package:
   ```bash
   cd /root/ros2_ws
   colcon build --packages-select a_star_planner
   source install/setup.bash
   ```

### Method 2: Copy package into container (if no local folder)
1. Copy `a_star_planner` into the container:
   ```bash
   docker cp a_star_planner ros2_gui:/root/ros2_ws/src/
   ```
2. Then inside the container build as above.

## Run
1. **Launch the planner node** in a separate terminal (or in background with `&`):
   ```bash
   ros2 run a_star_planner astar_node
   ```
2. **In another terminal** (inside the same container) launch rviz2:
   ```bash
   rviz2
   ```
   - Add display: **Add → By topic → /planned_path** (type `nav_msgs/Path`).
   - The path should appear immediately. If not, set `Fixed Frame = map` in `Global Options`.

3. The 10×10 obstacle grid is hardcoded in `astar_node.py`. The path is computed and published automatically.

## Screenshots
The obstacle grid and the result (path in rviz2) are stored in the `images/` folder of this repository.

## Repository
All source code and images are in this repository.

## Contact
Author: Ramil Mukhametzyanov
