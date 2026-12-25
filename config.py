
# ==========================================
# CONFIGURATION - ZOMBIE ESCAPE
# ==========================================

# Ukuran jendela game
SCREEN_WIDTH = 1100
SCREEN_HEIGHT = 720
FPS = 60

# Ukuran peta
ROWS = 15
COLS = 15
TILE_SIZE = 36

# Posisi peta pada layar
MAP_X = 35
MAP_Y = 120

# Warna tampilan
COLOR_BACKGROUND = (20, 25, 34)
COLOR_PANEL = (32, 40, 52)
COLOR_PANEL_BORDER = (65, 78, 95)

COLOR_NORMAL = (55, 72, 78)
COLOR_BUILDING = (48, 53, 63)
COLOR_RUBBLE = (145, 105, 62)
COLOR_DANGER = (145, 67, 75)

COLOR_GRID = (30, 39, 47)
COLOR_WHITE = (240, 243, 247)
COLOR_MUTED = (160, 171, 185)

# Rintangan atau bangunan
# Koordinat menggunakan format (baris, kolom)
OBSTACLES = {
    (1, 3), (1, 4), (1, 5),
    (2, 5), (3, 5),

    (5, 1), (5, 2), (5, 3),

    (5, 9), (6, 9), (7, 9),

    (9, 4), (9, 5), (9, 6),

    (11, 11), (12, 11), (13, 11)
}

# Jalan berpuing dengan biaya 3
RUBBLE_TILES = {
    (0, 5), (2, 8), (4, 6),
    (6, 3), (8, 10), (10, 7),
    (12, 5)
}

# Zona berbahaya dengan biaya 5
DANGER_TILES = {
    (3, 10), (4, 11), (7, 4),
    (8, 13), (11, 6), (13, 8)
}

# Titik awal dan lokasi tujuan
POINTS = {
    "S": (0, 0),
    "F": (2, 12),
    "W": (4, 2),
    "R": (6, 7),
    "M": (7, 12),
    "B": (10, 3),
    "H": (13, 2),
    "E": (14, 14)
}

# Nama lokasi
POINT_NAMES = {
    "S": "Starting Point",
    "F": "Food Supply",
    "W": "Water Supply",
    "R": "Radio Station",
    "M": "Medical Supply",
    "B": "Battery Supply",
    "H": "Safe House",
    "E": "Evacuation Zone"
}

# Warna masing-masing lokasi
POINT_COLORS = {
    "S": (70, 200, 120),
    "F": (240, 190, 70),
    "W": (70, 165, 235),
    "R": (180, 130, 240),
    "M": (235, 100, 110),
    "B": (245, 215, 75),
    "H": (80, 205, 190),
    "E": (245, 245, 245)
}
