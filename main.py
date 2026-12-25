
import sys
import pygame

from config import *

from game.map import draw_city_map
from game.player import Player
from game.agent import PathFollower
from game.mission import MissionManager

from ai.bfs import bfs_search
from ai.astar import astar_search
from ai.fuzzy import fuzzy_inference


# ==========================================
# 1. INITIALIZATION
# ==========================================

pygame.init()

screen = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

pygame.display.set_caption(
    "Zombie Escape: Last Survivor"
)

clock = pygame.time.Clock()


# ==========================================
# 2. FONT SETTINGS
# ==========================================

title_font = pygame.font.SysFont(
    "arial", 34, bold=True
)

section_font = pygame.font.SysFont(
    "arial", 20, bold=True
)

small_font = pygame.font.SysFont(
    "arial", 13
)

terrain_font = pygame.font.SysFont(
    "arial", 15, bold=True
)

marker_font = pygame.font.SysFont(
    "arial", 16, bold=True
)


# ==========================================
# 3. CREATE PLAYER AND AI
# ==========================================

# Membuat karakter pada Starting Point
player = Player(
    POINTS["S"]
)

# Sistem pergerakan otomatis
path_follower = PathFollower(
    player,
    step_delay_ms=180
)

# Sistem pengelolaan misi
mission_manager = MissionManager(
    required_supplies=3
)


# ==========================================
# 4. GAME VARIABLES
# ==========================================

current_path = []

current_path_color = (75, 220, 255)

current_result = None

current_algorithm = None

fuzzy_result = None

selected_goal_key = None

# Kondisi awal karakter
energy_level = 90

danger_level = 10

# Warna jalur algoritma
BFS_COLOR = (75, 220, 255)

ASTAR_COLOR = (255, 180, 65)

FUZZY_COLOR = (185, 130, 255)


# ==========================================
# 5. TEXT HELPER
# ==========================================

def draw_text(text, font, color, x, y):

    surface = font.render(
        str(text),
        True,
        color
    )

    screen.blit(
        surface,
        (x, y)
    )


# ==========================================
# 6. CLEAR PREVIOUS RESULTS
# ==========================================

def clear_results():

    global current_path
    global current_result
    global current_algorithm
    global fuzzy_result
    global selected_goal_key

    path_follower.stop()

    current_path = []

    current_result = None

    current_algorithm = None

    fuzzy_result = None

    selected_goal_key = None


# ==========================================
# 7. RESET GAME
# ==========================================

def reset_game():

    global energy_level
    global danger_level
    global current_path_color

    # Menghentikan gerakan otomatis
    path_follower.stop()

    # Mengembalikan karakter ke titik awal
    player.row, player.col = POINTS["S"]

    # Mengembalikan kondisi karakter
    energy_level = 90

    danger_level = 10

    # Mengulang sistem misi
    mission_manager.reset()

    # Menghapus seluruh hasil sebelumnya
    clear_results()

    # Mengembalikan warna jalur
    current_path_color = BFS_COLOR

    print("\n========== GAME RESET ==========")

    print("Player Position:", POINTS["S"])

    print("Energy Level:", energy_level)

    print("Danger Level:", danger_level)

    print("Mission Progress: 0/3")

    print("Game is ready for a new mission.")

    print("================================\n")


# ==========================================
# 8. PRINT SEARCH RESULTS
# ==========================================

def print_search_result(algorithm, result):

    print(
        f"\n========== {algorithm} RESULTS =========="
    )

    if not result["found"]:

        print("No path found.")

        print("========================================")

        return

    print(
        "Starting Position:",
        result["path"][0]
    )

    print(
        "Destination:",
        result["path"][-1]
    )

    print("\nPath:")

    print(
        " -> ".join(
            str(position)
            for position in result["path"]
        )
    )

    print(
        "\nNumber of Steps:",
        result["steps"]
    )

    print(
        "Total Cost:",
        result["total_cost"]
    )

    print(
        "Nodes Checked:",
        result["nodes_checked"]
    )

    print(
        f"Execution Time: {result['time_ms']:.6f} ms"
    )

    print("========================================\n")


# ==========================================
# 9. RUN BFS OR A* SEARCH
# ==========================================

def run_search(algorithm, goal_key):

    global current_path
    global current_path_color
    global current_result
    global current_algorithm
    global fuzzy_result
    global selected_goal_key

    # Menghentikan gerakan sebelumnya
    path_follower.stop()

    # Posisi karakter saat ini
    start = (
        player.row,
        player.col
    )

    # Koordinat tujuan
    goal = POINTS[goal_key]

    # Menjalankan algoritma
    if algorithm == "BFS":

        current_result = bfs_search(
            start,
            goal
        )

        current_path_color = BFS_COLOR

    elif algorithm == "A*":

        current_result = astar_search(
            start,
            goal
        )

        current_path_color = ASTAR_COLOR

    current_algorithm = algorithm

    selected_goal_key = goal_key

    fuzzy_result = None

    # Menyimpan jalur hasil pencarian
    if current_result["found"]:

        current_path = current_result["path"]

    else:

        current_path = []

    print_search_result(
        algorithm,
        current_result
    )


# ==========================================
# 10. RUN FUZZY + MISSION MANAGER + A*
# ==========================================

def run_fuzzy_agent():

    global current_path
    global current_path_color
    global current_result
    global current_algorithm
    global fuzzy_result
    global selected_goal_key

    # Memeriksa status permainan
    if mission_manager.is_completed():

        print("Seluruh misi sudah selesai.")

        return

    # Menghentikan gerakan sebelumnya
    path_follower.stop()

    # ======================================
    # FUZZY INFERENCE
    # ======================================

    fuzzy_result = fuzzy_inference(
        energy_level,
        danger_level
    )

    # Posisi karakter
    start = (
        player.row,
        player.col
    )

    # Memeriksa jumlah persediaan
    collected, required = (
        mission_manager.get_progress()
    )

    # Jika persediaan sudah mencukupi,
    # tujuan harus tetap Evacuation Zone.
    # Jika belum, gunakan target hasil Fuzzy.
    if collected < required:

        preferred_key = fuzzy_result["target_key"]

    else:

        preferred_key = None

    # ======================================
    # MISSION MANAGER
    # ======================================

    selected_goal_key, current_result = (
        mission_manager.choose_next_goal(
            fuzzy_result["priority"],
            start,
            preferred_key=preferred_key
        )
    )

    current_algorithm = "FUZZY + A*"

    current_path_color = FUZZY_COLOR

    # Memastikan tujuan ditemukan
    if (
        selected_goal_key is None
        or current_result is None
    ):

        current_path = []

        print("Tidak ditemukan tujuan yang dapat dijangkau.")

        return

    # Menyimpan hasil jalur
    if current_result["found"]:

        current_path = current_result["path"]

    else:

        current_path = []

    # ======================================
    # DISPLAY FUZZY RESULTS
    # ======================================

    print("\n========== FUZZY DECISION ==========")

    print(
        "Energy Level:",
        energy_level
    )

    print(
        "Danger Level:",
        danger_level
    )

    print(
        f"Fuzzy Output: {fuzzy_result['output']:.2f}"
    )

    print(
        "Priority:",
        fuzzy_result["priority"].upper()
    )

    print(
        "Fuzzy Target:",
        fuzzy_result["target_name"]
    )

    print(
        "Mission Target:",
        POINT_NAMES[selected_goal_key]
    )

    print(
        f"Supplies: {collected}/{required}"
    )

    print("====================================")

    # ======================================
    # DISPLAY A* RESULTS
    # ======================================

    print_search_result(
        current_algorithm,
        current_result
    )


# ==========================================
# 11. FUZZY PRESET
# ==========================================

def set_fuzzy_preset(preset):

    global energy_level
    global danger_level

    # Preset 1: Eksplorasi
    if preset == 1:

        energy_level = 90

        danger_level = 10

    # Preset 2: Kondisi berbahaya
    elif preset == 2:

        energy_level = 20

        danger_level = 90

    # Preset 3: Kondisi sedang
    elif preset == 3:

        energy_level = 50

        danger_level = 50

    print(
        f"\nFUZZY PRESET {preset}"
    )

    print(
        f"Energy: {energy_level}"
    )

    print(
        f"Danger: {danger_level}"
    )

    run_fuzzy_agent()


# ==========================================
# 12. UPDATE CHARACTER CONDITION
# ==========================================

def apply_destination_effect(goal_key):

    global energy_level
    global danger_level

    # Efek setiap lokasi dalam simulasi
    effects = {

        "F": (20, -5),

        "W": (15, -10),

        "R": (5, -15),

        "M": (30, -10),

        "B": (15, -5),

        "H": (20, -30),

        "E": (0, 0)

    }

    energy_change, danger_change = effects.get(
        goal_key,
        (0, 0)
    )

    # Memperbarui energi
    energy_level = max(
        0,
        min(100, energy_level + energy_change)
    )

    # Memperbarui tingkat bahaya
    danger_level = max(
        0,
        min(100, danger_level + danger_change)
    )

    print("\nCHARACTER CONDITION UPDATED")

    print("Energy:", energy_level)

    print("Danger:", danger_level)


# ==========================================
# 13. HANDLE MISSION ARRIVAL
# ==========================================

def handle_mission_arrival():

    goal_key = selected_goal_key

    if goal_key is None:

        return

    print("\n========== MISSION ARRIVAL ==========")

    print(
        "Reached:",
        POINT_NAMES[goal_key]
    )

    # Mencatat lokasi yang sudah dikunjungi
    mission_manager.complete_goal(
        goal_key
    )

    # ======================================
    # EVACUATION COMPLETED
    # ======================================

    if goal_key == "E":

        print("\n====================================")

        print("SURVIVOR SUCCESSFULLY EVACUATED!")

        print("ALL MISSIONS COMPLETED!")

        print("====================================\n")

        return

    # ======================================
    # UPDATE CHARACTER CONDITION
    # ======================================

    apply_destination_effect(
        goal_key
    )

    collected, required = (
        mission_manager.get_progress()
    )

    print(
        f"SUPPLY PROGRESS: {collected}/{required}"
    )

    # ======================================
    # SELECT NEXT MISSION
    # ======================================

    run_fuzzy_agent()

    # Menjalankan rute berikutnya secara otomatis
    if (
        current_result is not None
        and current_result["found"]
        and current_path
    ):

        started = path_follower.start(
            current_path
        )

        print(
            "Next mission started:",
            started
        )


# ==========================================
# 14. DRAW INFORMATION PANEL
# ==========================================

def draw_information_panel():

    panel = pygame.Rect(
        610,
        110,
        455,
        605
    )

    pygame.draw.rect(
        screen,
        COLOR_PANEL,
        panel,
        border_radius=12
    )

    pygame.draw.rect(
        screen,
        COLOR_PANEL_BORDER,
        panel,
        2,
        border_radius=12
    )

    # ======================================
    # CITY INFORMATION
    # ======================================

    draw_text(
        "CITY INFORMATION",
        section_font,
        COLOR_WHITE,
        635,
        130
    )

    draw_text(
        "Zombie Escape - Environment Map",
        small_font,
        COLOR_MUTED,
        635,
        158
    )

    # ======================================
    # TERRAIN LEGEND
    # ======================================

    draw_text(
        "TERRAIN LEGEND",
        section_font,
        COLOR_WHITE,
        635,
        185
    )

    legends = [

        ("Normal Road - Cost 1", COLOR_NORMAL),

        ("Rubble Road - Cost 3", COLOR_RUBBLE),

        ("Danger Zone - Cost 5", COLOR_DANGER),

        ("Building - Blocked", COLOR_BUILDING)

    ]

    for index, (label, color) in enumerate(legends):

        y = 215 + index * 27

        pygame.draw.rect(
            screen,
            color,
            (638, y, 20, 20),
            border_radius=4
        )

        draw_text(
            label,
            small_font,
            COLOR_WHITE,
            675,
            y + 2
        )

    # ======================================
    # MISSION LOCATIONS
    # ======================================

    draw_text(
        "MISSION LOCATIONS",
        section_font,
        COLOR_WHITE,
        635,
        335
    )

    locations = [

        ("S", "Starting Point"),

        ("F", "Food Supply"),

        ("W", "Water Supply"),

        ("R", "Radio Station"),

        ("M", "Medical Supply"),

        ("B", "Battery Supply"),

        ("H", "Safe House"),

        ("E", "Evacuation Zone")

    ]

    for index, (key, name) in enumerate(locations):

        col = index % 2

        row = index // 2

        x = 638 + col * 205

        y = 365 + row * 23

        pygame.draw.circle(
            screen,
            POINT_COLORS[key],
            (x + 8, y + 8),
            7
        )

        draw_text(
            name,
            small_font,
            COLOR_WHITE,
            x + 22,
            y
        )

    # ======================================
    # FUZZY DECISION
    # ======================================

    draw_text(
        "FUZZY DECISION",
        section_font,
        COLOR_WHITE,
        635,
        470
    )

    draw_text(
        f"Energy: {energy_level} | Danger: {danger_level}",
        small_font,
        COLOR_WHITE,
        635,
        495
    )

    if fuzzy_result is None:

        draw_text(
            "Fuzzy: Not evaluated",
            small_font,
            COLOR_MUTED,
            635,
            518
        )

        draw_text(
            "Target: Not selected",
            small_font,
            COLOR_MUTED,
            635,
            540
        )

    else:

        draw_text(
            f"Output: {fuzzy_result['output']:.2f}",
            small_font,
            COLOR_WHITE,
            635,
            518
        )

        draw_text(
            f"Priority: {fuzzy_result['priority'].upper()}",
            small_font,
            COLOR_WHITE,
            635,
            540
        )

        if selected_goal_key is not None:

            draw_text(
                f"Target: {POINT_NAMES[selected_goal_key]}",
                small_font,
                COLOR_WHITE,
                635,
                562
            )

    # ======================================
    # MISSION PROGRESS
    # ======================================

    draw_text(
        "MISSION PROGRESS",
        section_font,
        COLOR_WHITE,
        635,
        585
    )

    collected, required = (
        mission_manager.get_progress()
    )

    draw_text(
        f"Supplies Collected: {collected}/{required}",
        small_font,
        COLOR_WHITE,
        635,
        610
    )

    draw_text(
        f"Visited Locations: {len(mission_manager.visited)}",
        small_font,
        COLOR_WHITE,
        635,
        630
    )

    # ======================================
    # PATHFINDING STATUS
    # ======================================

    draw_text(
        "PATHFINDING STATUS",
        section_font,
        COLOR_WHITE,
        635,
        652
    )

    if mission_manager.is_completed():

        status = "MISSION COMPLETED!"

        status_color = (100, 220, 150)

    elif path_follower.active:

        status = "MOVING"

        status_color = (100, 220, 150)

    else:

        status = "READY"

        status_color = COLOR_MUTED

    draw_text(
        f"AI Movement: {status}",
        small_font,
        status_color,
        635,
        677
    )

    if (
        current_result is not None
        and current_result["found"]
    ):

        draw_text(
            f"{current_algorithm} | Steps: {current_result['steps']} | Cost: {current_result['total_cost']}",
            small_font,
            COLOR_WHITE,
            635,
            697
        )


# ==========================================
# 15. MAIN GAME LOOP
# ==========================================

running = True

while running:

    # ======================================
    # EVENT HANDLING
    # ======================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        elif event.type == pygame.KEYDOWN:

            # EXIT
            if event.key == pygame.K_ESCAPE:

                running = False

            # RESET
            elif event.key == pygame.K_r:

                reset_game()

            # BFS
            elif event.key == pygame.K_b:

                run_search(
                    "BFS",
                    "F"
                )

            # A*
            elif event.key == pygame.K_a:

                run_search(
                    "A*",
                    "F"
                )

            # FUZZY + MISSION + A*
            elif event.key == pygame.K_g:

                run_fuzzy_agent()

            # ==================================
            # FUZZY PRESETS
            # ==================================

            elif event.key == pygame.K_1:

                set_fuzzy_preset(1)

            elif event.key == pygame.K_2:

                set_fuzzy_preset(2)

            elif event.key == pygame.K_3:

                set_fuzzy_preset(3)

            # ==================================
            # CHANGE ENERGY
            # ==================================

            elif event.key == pygame.K_q:

                path_follower.stop()

                energy_level = max(
                    0,
                    energy_level - 10
                )

                clear_results()

            elif event.key == pygame.K_e:

                path_follower.stop()

                energy_level = min(
                    100,
                    energy_level + 10
                )

                clear_results()

            # ==================================
            # CHANGE DANGER
            # ==================================

            elif event.key == pygame.K_z:

                path_follower.stop()

                danger_level = max(
                    0,
                    danger_level - 10
                )

                clear_results()

            elif event.key == pygame.K_x:

                path_follower.stop()

                danger_level = min(
                    100,
                    danger_level + 10
                )

                clear_results()

            # ==================================
            # AUTOMATIC MOVEMENT
            # ==================================

            elif event.key == pygame.K_SPACE:

                print("\nSPACE TERDETEKSI!")

                if (
                    current_result is not None
                    and current_result["found"]
                    and current_path
                ):

                    print(
                        "Menjalankan gerakan otomatis..."
                    )

                    started = path_follower.start(
                        current_path
                    )

                    print(
                        "Status gerakan:",
                        started
                    )

                else:

                    print(
                        "Jalankan BFS, A*, atau Fuzzy terlebih dahulu."
                    )

            # ==================================
            # MANUAL MOVEMENT
            # ==================================

            elif event.key in [

                pygame.K_UP,
                pygame.K_DOWN,
                pygame.K_LEFT,
                pygame.K_RIGHT

            ]:

                path_follower.stop()

                clear_results()

                player.handle_event(event)

    # ======================================
    # 16. UPDATE AUTOMATIC MOVEMENT
    # ======================================

    movement_finished = path_follower.update()

    if movement_finished:

        print(
            "\nMISSION DESTINATION REACHED!"
        )

        # Sistem misi hanya berjalan ketika
        # pencarian menggunakan Fuzzy + A*.
        if current_algorithm == "FUZZY + A*":

            handle_mission_arrival()

    # ======================================
    # 17. DRAW BACKGROUND
    # ======================================

    screen.fill(
        COLOR_BACKGROUND
    )

    # ======================================
    # 18. DRAW HEADER
    # ======================================

    draw_text(
        "ZOMBIE ESCAPE",
        title_font,
        COLOR_WHITE,
        35,
        25
    )

    draw_text(
        "LAST SURVIVOR - CITY MAP",
        small_font,
        COLOR_MUTED,
        38,
        68
    )

    draw_text(
        "B: BFS | A: A* | G: FUZZY | SPACE: AUTO | R: RESET",
        small_font,
        COLOR_MUTED,
        38,
        91
    )

    # ======================================
    # 19. DRAW CITY MAP AND PATH
    # ======================================

    draw_city_map(
        screen,
        terrain_font,
        marker_font,
        current_path,
        current_path_color
    )

    # ======================================
    # 20. DRAW PLAYER
    # ======================================

    player.draw(
        screen,
        marker_font
    )

    # ======================================
    # 21. DRAW INFORMATION PANEL
    # ======================================

    draw_information_panel()

    # ======================================
    # 22. UPDATE DISPLAY
    # ======================================

    pygame.display.flip()

    clock.tick(FPS)


# ==========================================
# 23. CLOSE GAME
# ==========================================

pygame.quit()

sys.exit()
