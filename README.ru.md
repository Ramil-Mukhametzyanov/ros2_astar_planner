**Русская версия:** (это файл)
**English version:** [README.en.md](README.md)
**中文版本:** [README.zh.md](README.zh.md)

# ROS2 A* Planner for Mobile Robot

## Описание
Пакет `a_star_planner` реализует планировщик пути на основе алгоритма A* для ROS2 (Humble). Узел публикует путь в топик `/planned_path` (тип `nav_msgs/Path`).

## Требования
- ROS2 Humble
- Docker (рекомендуется) или нативная установка
- Python 3.10+
- Пакеты: `nav_msgs`, `geometry_msgs`, `rviz2`

## Установка и сборка

### Способ 1: Монтирование локальной папки с пакетом (если у тебя уже есть `~/ros2_ws/src/a_star_planner` на хосте)
1. Убедись, что папка `a_star_planner` лежит в `~/ros2_ws/src/` на твоём компьютере.
2. Запусти контейнер с монтированием:
   ```bash
   docker run -it --name ros2_gui \
     --network host \
     --ipc=host \
     -e DISPLAY=$DISPLAY \
     -v /tmp/.X11-unix:/tmp/.X11-unix \
     -v ~/ros2_ws:/root/ros2_ws \
     osrf/ros:humble-desktop-full
   ```
3. Внутри контейнера собери пакет:
   ```bash
   cd /root/ros2_ws
   colcon build --packages-select a_star_planner
   source install/setup.bash
   ```

### Способ 2: Копирование пакета в контейнер (если нет локальной папки)
1. Скопируй папку `a_star_planner` в контейнер:
   ```bash
   docker cp a_star_planner ros2_gui:/root/ros2_ws/src/
   ```
2. Затем внутри контейнера собери (см. выше).

## Запуск
1. **Запусти узел планировщика** в отдельном терминале (или в фоне с `&`):
   ```bash
   ros2 run a_star_planner astar_node
   ```
2. **В другом терминале** (внутри того же контейнера) запусти rviz2:
   ```bash
   rviz2
   ```
   - Добавь дисплей: **Add → By topic → /planned_path** (тип `nav_msgs/Path`).
   - Путь должен отобразиться сразу. Если нет – в `Global Options` установи `Fixed Frame = map`.

3. Карта препятствий (10×10) задана внутри `astar_node.py`. Путь вычисляется и публикуется автоматически.

## Скриншоты
Изображение сетки с препятствиями и результат работы (путь в rviz2) сохранены в папке `images/` этого репозитория.

## Репозиторий
Все исходные коды и изображения находятся в текущем репозитории.

## Контакты
Автор: Рамиль Мухаметзянов
