
from config import POINTS, POINT_NAMES
from ai.astar import astar_search


class MissionManager:

    SUPPLY_KEYS = ("F", "W", "R", "M", "B")

    def __init__(self, required_supplies=3):

        self.required_supplies = required_supplies

        self.reset()

    # ======================================
    # RESET MISSION
    # ======================================

    def reset(self):

        self.visited = set()

        self.collected_supplies = set()

        self.completed = False

        self.current_goal = None

    # ======================================
    # SELECT NEXT GOAL
    # ======================================

    def choose_next_goal(
        self,
        priority,
        start,
        preferred_key=None
    ):

        if self.completed:

            return None, None

        # Jika persediaan sudah mencukupi
        # tujuan berikutnya adalah evakuasi.
        if len(self.collected_supplies) >= self.required_supplies:

            candidates = ["E"]

        else:

            priority_groups = {

                "rendah": ["F", "W", "R", "B"],

                "sedang": ["M", "W", "B"],

                "tinggi": ["H"]

            }

            # Tujuan default berdasarkan prioritas
            candidates = priority_groups.get(
                priority,
                priority_groups["sedang"]
            )

            candidates = [
                key for key in candidates
                if key not in self.visited
            ]

            # Mengutamakan target yang ditentukan Fuzzy
            if (
                preferred_key is not None
                and preferred_key not in self.visited
                and (
                    preferred_key in self.SUPPLY_KEYS
                    or preferred_key == "H"
                )
            ):

                candidates = [preferred_key]

            # Jika tujuan utama sudah dikunjungi,
            # memilih tujuan alternatif.
            if not candidates:

                candidates = [
                    key
                    for key in self.SUPPLY_KEYS
                    if key not in self.visited
                ]

            # Safe House sebagai alternatif
            if not candidates and "H" not in self.visited:

                candidates = ["H"]

            # Jika tidak ada tujuan lain
            # arahkan ke Evacuation Zone.
            if not candidates:

                candidates = ["E"]

        # ==================================
        # A* DESTINATION EVALUATION
        # ==================================

        options = []

        for key in candidates:

            goal = POINTS[key]

            result = astar_search(
                start,
                goal
            )

            if result["found"]:

                options.append(
                    (
                        result["total_cost"],
                        result["steps"],
                        key,
                        result
                    )
                )

        if not options:

            self.current_goal = None

            return None, None

        # Memilih biaya perjalanan minimum
        best_option = min(
            options,
            key=lambda item: (
                item[0],
                item[1]
            )
        )

        selected_key = best_option[2]

        selected_result = best_option[3]

        self.current_goal = selected_key

        return selected_key, selected_result

    # ======================================
    # COMPLETE DESTINATION
    # ======================================

    def complete_goal(self, goal_key):

        if goal_key is None:

            return

        self.visited.add(goal_key)

        # Menghitung persediaan yang berhasil dikumpulkan
        if goal_key in self.SUPPLY_KEYS:

            self.collected_supplies.add(goal_key)

        # Memeriksa keberhasilan evakuasi
        if goal_key == "E":

            self.completed = True

    # ======================================
    # MISSION PROGRESS
    # ======================================

    def get_progress(self):

        return (
            len(self.collected_supplies),
            self.required_supplies
        )

    # ======================================
    # CHECK GAME COMPLETION
    # ======================================

    def is_completed(self):

        return self.completed
