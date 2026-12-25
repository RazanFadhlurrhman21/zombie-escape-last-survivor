
import pygame

from config import (
    TILE_SIZE,
    MAP_X,
    MAP_Y,
    ROWS,
    COLS,
    OBSTACLES
)


class Player:

    def __init__(self, start_position):

        # Posisi awal karakter
        self.row, self.col = start_position

        # Warna karakter
        self.color = (80, 230, 150)

        # Ukuran karakter
        self.radius = 13

    def handle_event(self, event):

        # Gerakan hanya diproses ketika tombol ditekan
        if event.type != pygame.KEYDOWN:
            return

        movements = {
            pygame.K_UP: (-1, 0),
            pygame.K_DOWN: (1, 0),
            pygame.K_LEFT: (0, -1),
            pygame.K_RIGHT: (0, 1)
        }

        if event.key not in movements:
            return

        # Menghitung posisi berikutnya
        dr, dc = movements[event.key]

        next_row = self.row + dr
        next_col = self.col + dc

        # Memeriksa batas peta
        if not (0 <= next_row < ROWS):
            return

        if not (0 <= next_col < COLS):
            return

        # Mencegah karakter melewati bangunan
        if (next_row, next_col) in OBSTACLES:
            return

        # Memperbarui posisi karakter
        self.row = next_row
        self.col = next_col

    def draw(self, screen, font):

        # Mengubah koordinat grid menjadi koordinat layar
        center_x = MAP_X + self.col * TILE_SIZE + TILE_SIZE // 2
        center_y = MAP_Y + self.row * TILE_SIZE + TILE_SIZE // 2

        # Menggambar karakter
        pygame.draw.circle(
            screen,
            self.color,
            (center_x, center_y),
            self.radius
        )

        # Garis pinggir karakter
        pygame.draw.circle(
            screen,
            (230, 255, 240),
            (center_x, center_y),
            self.radius,
            2
        )

        # Simbol karakter
        text = font.render(
            "@",
            True,
            (20, 35, 28)
        )

        text_rect = text.get_rect(
            center=(center_x, center_y)
        )

        screen.blit(text, text_rect)
