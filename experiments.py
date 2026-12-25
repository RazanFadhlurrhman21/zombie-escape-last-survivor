
import csv
from statistics import mean, stdev

from config import POINTS

from ai.bfs import bfs_search
from ai.astar import astar_search


# ==========================================
# 1. EXPERIMENT CONFIGURATION
# ==========================================

REPEATS = 10

TEST_CASES = [

    (
        "Starting to Food",
        POINTS["S"],
        POINTS["F"]
    ),

    (
        "Starting to Water",
        POINTS["S"],
        POINTS["W"]
    ),

    (
        "Water to Radio",
        POINTS["W"],
        POINTS["R"]
    ),

    (
        "Battery to Safe House",
        POINTS["B"],
        POINTS["H"]
    ),

    (
        "Medical to Evacuation",
        POINTS["M"],
        POINTS["E"]
    )

]


# ==========================================
# 2. BENCHMARK FUNCTION
# ==========================================

def benchmark_algorithm(
    algorithm_name,
    algorithm_function,
    start,
    goal
):

    # Pengujian awal untuk pemanasan
    warmup = algorithm_function(
        start,
        goal
    )

    if not warmup["found"]:

        raise RuntimeError(
            f"{algorithm_name} cannot find path: "
            f"{start} -> {goal}"
        )

    results = []

    # Menjalankan algoritma sebanyak 10 kali
    for run in range(REPEATS):

        result = algorithm_function(
            start,
            goal
        )

        if not result["found"]:

            raise RuntimeError(
                f"Path not found on repetition {run + 1}"
            )

        results.append(result)

    # Mengambil hasil pengujian pertama
    representative = results[0]

    # Menghitung rata-rata waktu eksekusi
    avg_time = mean(
        item["time_ms"]
        for item in results
    )

    # Menghitung rata-rata simpul diperiksa
    avg_nodes = mean(
        item["nodes_checked"]
        for item in results
    )

    # Menghitung simpangan baku waktu
    time_std = stdev(
        item["time_ms"]
        for item in results
    )

    return {

        "algorithm": algorithm_name,

        "start": start,

        "goal": goal,

        "found": True,

        "steps": representative["steps"],

        "total_cost": representative["total_cost"],

        "nodes_checked": avg_nodes,

        "avg_time_ms": avg_time,

        "std_time_ms": time_std,

        "path": representative["path"]

    }


# ==========================================
# 3. RUN ALL EXPERIMENTS
# ==========================================

def run_all_experiments():

    all_results = []

    print("\n")
    print("=" * 65)

    print(
        " ZOMBIE ESCAPE - PATHFINDING EXPERIMENT"
    )

    print("=" * 65)

    print(
        f"\nJumlah pasangan titik: {len(TEST_CASES)}"
    )

    print(
        f"Pengulangan setiap algoritma: {REPEATS}"
    )

    print(
        "Total pengujian terukur:",
        len(TEST_CASES) * 2 * REPEATS
    )

    print("\n")

    # ======================================
    # EXPERIMENT LOOP
    # ======================================

    for case_number, (
        case_name,
        start,
        goal
    ) in enumerate(TEST_CASES, start=1):

        print("=" * 65)

        print(
            f"TEST CASE {case_number}: {case_name}"
        )

        print("Start:", start)

        print("Goal:", goal)

        print("-" * 65)

        # ----------------------------------
        # RUN BFS
        # ----------------------------------

        bfs_result = benchmark_algorithm(
            "BFS",
            bfs_search,
            start,
            goal
        )

        # ----------------------------------
        # RUN A*
        # ----------------------------------

        astar_result = benchmark_algorithm(
            "A*",
            astar_search,
            start,
            goal
        )

        # ----------------------------------
        # DISPLAY RESULTS
        # ----------------------------------

        for result in [
            bfs_result,
            astar_result
        ]:

            print(
                f"\nAlgorithm: {result['algorithm']}"
            )

            print(
                f"Steps: {result['steps']}"
            )

            print(
                f"Total Cost: {result['total_cost']}"
            )

            print(
                f"Average Nodes Checked: "
                f"{result['nodes_checked']:.2f}"
            )

            print(
                f"Average Time: "
                f"{result['avg_time_ms']:.6f} ms"
            )

            print(
                f"Time Standard Deviation: "
                f"{result['std_time_ms']:.6f} ms"
            )

            print(
                "Path:",
                " -> ".join(
                    str(position)
                    for position in result["path"]
                )
            )

            # Menyimpan hasil
            all_results.append({

                "case": case_name,

                **result

            })

        # ----------------------------------
        # COMPARISON
        # ----------------------------------

        print("\nCOMPARISON:")

        if (
            astar_result["total_cost"]
            < bfs_result["total_cost"]
        ):

            print(
                "A* menghasilkan total biaya lebih rendah."
            )

        elif (
            astar_result["total_cost"]
            > bfs_result["total_cost"]
        ):

            print(
                "BFS menghasilkan total biaya lebih rendah."
            )

        else:

            print(
                "Kedua algoritma menghasilkan biaya yang sama."
            )

        print("=" * 65)

    # ======================================
    # 4. SAVE RESULTS TO CSV
    # ======================================

    filename = "hasil_eksperimen_pencarian.csv"

    fieldnames = [

        "case",
        "algorithm",
        "start",
        "goal",
        "found",
        "steps",
        "total_cost",
        "nodes_checked",
        "avg_time_ms",
        "std_time_ms",
        "path"

    ]

    with open(
        filename,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for result in all_results:

            row = result.copy()

            # Mengubah jalur menjadi teks
            row["path"] = " -> ".join(
                str(position)
                for position in result["path"]
            )

            # Format angka agar mudah dibaca
            row["nodes_checked"] = (
                f"{result['nodes_checked']:.2f}"
            )

            row["avg_time_ms"] = (
                f"{result['avg_time_ms']:.6f}"
            )

            row["std_time_ms"] = (
                f"{result['std_time_ms']:.6f}"
            )

            writer.writerow(row)

    # ======================================
    # 5. EXPERIMENT SUMMARY
    # ======================================

    print("\n")

    print("=" * 65)

    print(
        "ALL EXPERIMENTS COMPLETED"
    )

    print(
        "Jumlah pasangan titik:",
        len(TEST_CASES)
    )

    print(
        "Pengulangan per algoritma:",
        REPEATS
    )

    print(
        "Total pengujian terukur:",
        len(all_results) * REPEATS
    )

    print(
        "Jumlah baris hasil CSV:",
        len(all_results)
    )

    print(
        "Results saved to:",
        filename
    )

    print("=" * 65)


# ==========================================
# 6. MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    run_all_experiments()
