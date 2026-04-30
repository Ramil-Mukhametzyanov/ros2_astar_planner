#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Path
from geometry_msgs.msg import PoseStamped
import heapq

class AStarPlanner(Node):
    def __init__(self):
        super().__init__('astar_planner')
        self.path_pub = self.create_publisher(Path, '/planned_path', 10)
        self.timer = self.create_timer(2.0, self.publish_path)
        self.get_logger().info('A* planner node started')

    def heuristic(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def astar(self, grid, start, goal):
        rows, cols = len(grid), len(grid[0])
        open_set = []
        heapq.heappush(open_set, (0, start))
        came_from = {}
        g_score = {start: 0}
        f_score = {start: self.heuristic(start, goal)}
        while open_set:
            _, current = heapq.heappop(open_set)
            if current == goal:
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.append(start)
                return path[ : : -1]
            for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
                neighbor = (current[0] + dx, current[1] + dy)
                if 0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols and grid[neighbor[0]][neighbor[1]] == 0:
                    tentative = g_score[current] + 1
                    if tentative < g_score.get(neighbor, float('inf')):
                        came_from[neighbor] = current
                        g_score[neighbor] = tentative
                        f_score[neighbor] = tentative + self.heuristic(neighbor, goal)
                        heapq.heappush(open_set, (f_score[neighbor], neighbor))
        return []

    def publish_path(self):
        grid = [[0] * 10 for _ in range(10)]

        # obstacles
        grid[5][5] = 1
        grid[0][5] = 1
        grid[5][0] = 1
        grid[9][5] = 1
        grid[5][9] = 1

        start = (0,0)
        goal = (9,9)
        path = self.astar(grid, start, goal)
        if not path:
            self.get_logger().warn("No path found")
            return
        ros_path = Path()
        ros_path.header.stamp = self.get_clock().now().to_msg()
        ros_path.header.frame_id = 'map'
        for (x, y) in path:
            pose = PoseStamped()
            pose.header = ros_path.header
            pose.pose.position.x = float(x)
            pose.pose.position.y = float(y)
            ros_path.poses.append(pose)
        self.path_pub.publish(ros_path)
        self.get_logger().info(f"Published path with {len(path)} points")

def main(args = None):
    rclpy.init(args = args)
    node = AStarPlanner()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

