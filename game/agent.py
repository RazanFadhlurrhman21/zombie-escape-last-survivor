
import pygame


class PathFollower:

    def __init__(self, player, step_delay_ms=180):

        self.player = player
        self.step_delay_ms = step_delay_ms

        self.path = []
        self.next_index = 0

        self.active = False
        self.last_move_time = 0

    def start(self, path):

        if not path or len(path) < 2:
            print("Tidak ada rute untuk dijalankan.")
            return False

        # Memastikan awal rute sesuai posisi karakter
        current_position = (
            self.player.row,
            self.player.col
        )

        if path[0] != current_position:
            print("Posisi karakter tidak sesuai dengan awal rute.")
            return False

        self.path = list(path)
        self.next_index = 1

        self.active = True

        self.last_move_time = pygame.time.get_ticks()

        print("\nAI MOVEMENT STARTED")

        return True

    def update(self):

        if not self.active:
            return False

        current_time = pygame.time.get_ticks()

        if current_time - self.last_move_time < self.step_delay_ms:
            return False

        if self.next_index < len(self.path):

            next_position = self.path[self.next_index]

            self.player.row = next_position[0]
            self.player.col = next_position[1]

            self.next_index += 1

            self.last_move_time = current_time

        if self.next_index >= len(self.path):

            self.active = False

            print("\nAI MOVEMENT COMPLETED")

            print(
                "Final Position:",
                (self.player.row, self.player.col)
            )

            return True

        return False

    def stop(self):

        self.active = False
        self.path = []
        self.next_index = 0
