
import pygame

from config import (
    ROWS,
    COLS,
    TILE_SIZE,
    MAP_X,
    MAP_Y,
    OBSTACLES,
    RUBBLE_TILES,
    DANGER_TILES,
    POINTS,
    POINT_COLORS,
    COLOR_NORMAL,
    COLOR_BUILDING,
    COLOR_RUBBLE,
    COLOR_DANGER,
    COLOR_GRID,
)


# ==========================================
# DRAW CITY MAP
# ==========================================

def draw_city_map(
    screen,
    terrain_font,
    marker_font,
    path=None,
    path_color=(75, 220, 255)
):

    # ======================================
    # 1. DRAW GRID AND TERRAIN
    # ======================================

    for row in range(ROWS):

        for col in range(COLS):

            position = (row, col)

            x = MAP_X + col * TILE_SIZE
            y = MAP_Y + row * TILE_SIZE

            rect = pygame.Rect(
                x,
                y,
                TILE_SIZE,
                TILE_SIZE
            )

            # Menentukan jenis medan
            if position in OBSTACLES:
                color = COLOR_BUILDING

            elif position in DANGER_TILES:
                color = COLOR_DANGER

            elif position in RUBBLE_TILES:
                color = COLOR_RUBBLE

            else:
                color = COLOR_NORMAL

            # Menggambar kotak grid
            pygame.draw.rect(
                screen,
                color,
                rect
            )

            # Garis pembatas grid
            pygame.draw.rect(
                screen,
                COLOR_GRID,
                rect,
                1
            )

            # ==================================
            # BUILDING
            # ==================================

            if position in OBSTACLES:

                building_rect = rect.inflate(
                    -9,
                    -9
                )

                pygame.draw.rect(
                    screen,
                    (75, 83, 96),
                    building_rect,
                    2
                )

            # ==================================
            # RUBBLE
            # ==================================

            elif position in RUBBLE_TILES:

                text = terrain_font.render(
                    "3",
                    True,
                    (255, 240, 205)
                )

                text_rect = text.get_rect(
                    center=rect.center
                )

                screen.blit(
                    text,
                    text_rect
                )

            # ==================================
            # DANGER ZONE
            # ==================================

            elif position in DANGER_TILES:

                text = terrain_font.render(
                    "5",
                    True,
                    (255, 225, 225)
                )

                text_rect = text.get_rect(
                    center=rect.center
                )

                screen.blit(
                    text,
                    text_rect
                )

    # ======================================
    # 2. DRAW PATH
    # ======================================

    if path and len(path) > 1:

        centers = []

        for row, col in path:

            center_x = (
                MAP_X
                + col * TILE_SIZE
                + TILE_SIZE // 2
            )

            center_y = (
                MAP_Y
                + row * TILE_SIZE
                + TILE_SIZE // 2
            )

            centers.append(
                (center_x, center_y)
            )

        # Menggambar garis jalur
        for i in range(len(centers) - 1):

            pygame.draw.line(
                screen,
                path_color,
                centers[i],
                centers[i + 1],
                5
            )

        # Menggambar titik jalur
        for center in centers:

            pygame.draw.circle(
                screen,
                path_color,
                center,
                4
            )

    # ======================================
    # 3. DRAW MISSION LOCATIONS
    # ======================================

    for label, position in POINTS.items():

        row, col = position

        center_x = (
            MAP_X
            + col * TILE_SIZE
            + TILE_SIZE // 2
        )

        center_y = (
            MAP_Y
            + row * TILE_SIZE
            + TILE_SIZE // 2
        )

        color = POINT_COLORS[label]

        # Lingkaran lokasi
        pygame.draw.circle(
            screen,
            color,
            (center_x, center_y),
            13
        )

        # Huruf penanda lokasi
        marker = marker_font.render(
            label,
            True,
            (20, 25, 34)
        )

        marker_rect = marker.get_rect(
            center=(center_x, center_y)
        )

        screen.blit(
            marker,
            marker_rect
        )
