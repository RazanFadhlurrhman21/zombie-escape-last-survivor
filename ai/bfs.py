
from collections import deque
from time import perf_counter

from config import (
    ROWS,
    COLS,
    OBSTACLES,
    RUBBLE_TILES,
    DANGER_TILES
)


# ==========================================
# BREADTH FIRST SEARCH
# ==========================================

def bfs_search(start, goal):

    start_time = perf_counter()

    # Memastikan posisi valid
    def is_valid(position):

        row, col = position

        return (
            0 <= row < ROWS
            and 0 <= col < COLS
            and position not in OBSTACLES
        )

    if not is_valid(start) or not is_valid(goal):

        return {
            "found": False,
            "path": [],
            "steps": 0,
            "total_cost": 0,
            "nodes_checked": 0,
            "time_ms": (perf_counter() - start_time) * 1000
        }

    # Queue untuk BFS
    queue = deque([start])

    # Menyimpan asal setiap simpul
    parents = {
        start: None
    }

    # Urutan gerakan: atas, kanan, bawah, kiri
    directions = [
        (-1, 0),
        (0, 1),
        (1, 0),
        (0, -1)
    ]

    nodes_checked = 0

    # Proses pencarian
    while queue:

        current = queue.popleft()

        nodes_checked += 1

        # Jika tujuan ditemukan
        if current == goal:
            break

        row, col = current

        # Memeriksa tetangga
        for dr, dc in directions:

            next_position = (
                row + dr,
                col + dc
            )

            if (
                is_valid(next_position)
                and next_position not in parents
            ):

                parents[next_position] = current

                queue.append(next_position)

    # Jika tidak ditemukan jalur
    if goal not in parents:

        return {
            "found": False,
            "path": [],
            "steps": 0,
            "total_cost": 0,
            "nodes_checked": nodes_checked,
            "time_ms": (perf_counter() - start_time) * 1000
        }

    # ======================================
    # RECONSTRUCT PATH
    # ======================================

    path = []

    current = goal

    while current is not None:

        path.append(current)

        current = parents[current]

    path.reverse()

    # ======================================
    # CALCULATE TOTAL COST
    # ======================================

    total_cost = 0

    for position in path[1:]:

        if position in RUBBLE_TILES:
            total_cost += 3

        elif position in DANGER_TILES:
            total_cost += 5

        else:
            total_cost += 1

    # Jumlah perpindahan
    steps = len(path) - 1

    # Waktu eksekusi
    execution_time = (
        perf_counter() - start_time
    ) * 1000

    # Mengembalikan hasil pencarian
    return {
        "found": True,
        "path": path,
        "steps": steps,
        "total_cost": total_cost,
        "nodes_checked": nodes_checked,
        "time_ms": execution_time
    }
