**中文版本:** (本文件)
**English version:** [README.en.md](README.md)
**Русская версия:** [README.ru.md](README.ru.md)

---

# 用于移动机器人的 ROS2 A* 路径规划器

## 简介
`a_star_planner` 包实现了基于 A* 算法的 ROS2 (Humble) 路径规划器。节点将计算出的路径发布到 `/planned_path` 话题（`nav_msgs/Path` 类型）。

## 依赖要求
- ROS2 Humble
- Docker (推荐) 或原生安装
- Python 3.10+
- 软件包：`nav_msgs`, `geometry_msgs`, `rviz2`

## 安装与编译

### 方法1：挂载本地文件夹（如果宿主机上已存在 `~/ros2_ws/src/a_star_planner`）
1. 确保 `a_star_planner` 文件夹位于宿主机的 `~/ros2_ws/src/` 中。
2. 运行容器并挂载目录：
   ```bash
   docker run -it --name ros2_gui \
     --network host \
     --ipc=host \
     -e DISPLAY=$DISPLAY \
     -v /tmp/.X11-unix:/tmp/.X11-unix \
     -v ~/ros2_ws:/root/ros2_ws \
     osrf/ros:humble-desktop-full
   ```
3. 在容器内部编译包：
   ```bash
   cd /root/ros2_ws
   colcon build --packages-select a_star_planner
   source install/setup.bash
   ```

### 方法2：将包复制到容器中（如果本地没有对应文件夹）
1. 将 `a_star_planner` 文件夹复制到容器：
   ```bash
   docker cp a_star_planner ros2_gui:/root/ros2_ws/src/
   ```
2. 然后按照上述方法在容器内编译。

## 运行
1. **启动规划器节点**（在单独终端中，或添加 `&` 后台运行）：
   ```bash
   ros2 run a_star_planner astar_node
   ```
2. **在另一个终端**（同一个容器内）启动 rviz2：
   ```bash
   rviz2
   ```
   - 添加显示：**Add → By topic → /planned_path**（类型 `nav_msgs/Path`）。
   - 路径应立刻显示。如果没有，请在 `Global Options` 中设置 `Fixed Frame = map`。

3. 10×10 的障碍物网格在 `astar_node.py` 中硬编码。路径将被自动计算并发布。

## 截图
障碍物网格和 rviz2 中的路径结果保存在本仓库的 `images/` 文件夹中。

## 仓库
所有源代码和图片均位于本仓库。

## 联系方式
作者： Ramil Mukhametzyanov
