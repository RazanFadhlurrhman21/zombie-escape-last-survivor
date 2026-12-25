
import heapq
from itertools import count
from time import perf_counter

from config import (
    ROWS,
    COLS,
    OBSTACLES,
    RUBBLE_TILES,
    DANGER_TILES
)


# ==========================================
# A* SEARCH ALGORITHM
# ==========================================

def astar_search(start, goal):

    start_time = perf_counter()

    # ======================================
    # 1. VALIDATE POSITION
    # ======================================

    def is_valid(position):

        row, col = position

        return (
            0 <= row < ROWS
            and 0 <= col < COLS
            and position not in OBSTACLES
        )

    # Memastikan posisi awal dan tujuan valid
    if not is_valid(start) or not is_valid(goal):

        return {
            "found": False,
            "path": [],
            "steps": 0,
            "total_cost": 0,
            "nodes_checked": 0,
            "time_ms": (perf_counter() - start_time) * 1000
        }

    # ======================================
    # 2. TERRAIN COST
    # ======================================

    def get_cost(position):

        if position in RUBBLE_TILES:
            return 3

        elif position in DANGER_TILES:
            return 5

        return 1

    # ======================================
    # 3. HEURISTIC FUNCTION
    # ======================================

    def heuristic(position):

        row, col = position
        goal_row, goal_col = goal

        # Manhattan Distance
        distance = (
            abs(row - goal_row)
            + abs(col - goal_col)
        )

        # Biaya minimum setiap langkah adalah 1
        return distance * 1

    # ======================================
    # 4. INITIALIZE A*
    # ======================================

    # Priority queue:
    # (f_score, h_score, counter, position, g_score)

    tie_breaker = count()

    open_list = []

    heapq.heappush(
        open_list,
        (
            heuristic(start),
            heuristic(start),
            next(tie_breaker),
            start,
            0
        )
    )

    # Biaya terbaik dari start menuju setiap posisi
    g_score = {
        start: 0
    }

    # Menyimpan asal setiap posisi
    parents = {
        start: None
    }

    # Empat arah gerakan
    directions = [
        (-1, 0),
        (0, 1),
        (1, 0),
        (0, -1)
    ]

    nodes_checked = 0
    found = False

    # ======================================
    # 5. A* SEARCH PROCESS
    # ======================================

    while open_list:

        (
            current_f,
            current_h,
            _,
            current,
            current_g
        ) = heapq.heappop(open_list)

        # Mengabaikan data antrean yang sudah tidak terbaru
        if current_g != g_score.get(current):
            continue

        nodes_checked += 1

        # Tujuan ditemukan
        if current == goal:

            found = True
            break

        row, col = current

        # Memeriksa semua tetangga
        for dr, dc in directions:

            next_position = (
                row + dr,
                col + dc
            )

            # Memastikan posisi bisa dilewati
            if not is_valid(next_position):
                continue

            # Menghitung biaya menuju tetangga
            tentative_g = (
                current_g + get_cost(next_position)
            )

            # Memperbarui jika ditemukan biaya lebih rendah
            if tentative_g < g_score.get(
                next_position, float("inf")
            ):

                parents[next_position] = current

                g_score[next_position] = tentative_g

                h_score = heuristic(next_position)

                f_score = tentative_g + h_score

                heapq.heappush(
                    open_list,
                    (
                        f_score,
                        h_score,
                        next(tie_breaker),
                        next_position,
                        tentative_g
                    )
                )

    # ======================================
    # 6. NO PATH FOUND
    # ======================================

    if not found:

        return {
            "found": False,
            "path": [],
            "steps": 0,
            "total_cost": 0,
            "nodes_checked": nodes_checked,
            "time_ms": (perf_counter() - start_time) * 1000
        }

    # ======================================
    # 7. RECONSTRUCT PATH
    # ======================================

    path = []

    current = goal

    while current is not None:

        path.append(current)

        current = parents[current]

    path.reverse()

    # ======================================
    # 8. CALCULATE RESULTS
    # ======================================

    steps = len(path) - 1

    total_cost = g_score[goal]

    execution_time = (
        perf_counter() - start_time
    ) * 1000

    return {
        "found": True,
        "path": path,
        "steps": steps,
        "total_cost": total_cost,
        "nodes_checked": nodes_checked,
        "time_ms": execution_time
    }
