
import csv
import matplotlib.pyplot as plt

from config import POINTS

from ai.fuzzy import (
    fuzzy_inference,
    get_input_membership,
    get_output_membership
)

from ai.astar import astar_search


# ==========================================
# 1. EXPERIMENT CONFIGURATION
# ==========================================

START_POSITION = POINTS["S"]

TEST_CASES = [

    ("Batas minimum", 0, 0),

    ("Bahaya maksimum", 0, 100),

    ("Energi maksimum", 100, 0),

    ("Semua maksimum", 100, 100),

    ("Kondisi sedang", 50, 50),

    ("Energi rendah", 20, 30),

    ("Eksplorasi", 90, 10),

    ("Kondisi berbahaya", 20, 90)

]


# ==========================================
# 2. RUN FUZZY EXPERIMENTS
# ==========================================

def run_fuzzy_experiments():

    results = []

    print("\n")
    print("=" * 65)
    print(" ZOMBIE ESCAPE - FUZZY EXPERIMENTS")
    print("=" * 65)

    print("Jumlah kombinasi:", len(TEST_CASES))
    print("Posisi awal:", START_POSITION)

    for number, (
        case_name,
        energy,
        danger
    ) in enumerate(TEST_CASES, start=1):

        print("\n")
        print("-" * 65)

        print(f"TEST CASE {number}: {case_name}")

        # ==================================
        # FUZZY INFERENCE
        # ==================================

        fuzzy_result = fuzzy_inference(
            energy,
            danger
        )

        priority = fuzzy_result["priority"]

        target_key = fuzzy_result["target_key"]

        target_name = fuzzy_result["target_name"]

        fuzzy_output = fuzzy_result["output"]

        # ==================================
        # A* PATHFINDING
        # ==================================

        goal = POINTS[target_key]

        route_result = astar_search(
            START_POSITION,
            goal
        )

        if route_result["found"]:

            route_text = " -> ".join(
                str(position)
                for position in route_result["path"]
            )

        else:

            route_text = "No path found"

        # ==================================
        # SAVE EXPERIMENT RESULT
        # ==================================

        result = {

            "case": case_name,

            "energy": energy,

            "danger": danger,

            "energy_low": fuzzy_result[
                "energy_membership"
            ]["rendah"],

            "energy_medium": fuzzy_result[
                "energy_membership"
            ]["sedang"],

            "energy_high": fuzzy_result[
                "energy_membership"
            ]["tinggi"],

            "danger_low": fuzzy_result[
                "danger_membership"
            ]["rendah"],

            "danger_medium": fuzzy_result[
                "danger_membership"
            ]["sedang"],

            "danger_high": fuzzy_result[
                "danger_membership"
            ]["tinggi"],

            "fuzzy_output": fuzzy_output,

            "priority": priority,

            "target": target_name,

            "found": route_result["found"],

            "steps": route_result["steps"],

            "total_cost": route_result["total_cost"],

            "nodes_checked": route_result["nodes_checked"],

            "astar_time_ms": route_result["time_ms"],

            "route": route_text

        }

        results.append(result)

        # ==================================
        # DISPLAY RESULTS
        # ==================================

        print("Energy Level:", energy)
        print("Danger Level:", danger)

        print(f"Fuzzy Output: {fuzzy_output:.2f}")

        print("Priority:", priority.upper())

        print("Selected Target:", target_name)

        print("Path Found:", route_result["found"])

        print("Number of Steps:", route_result["steps"])

        print("Total Cost:", route_result["total_cost"])

        print("Nodes Checked:", route_result["nodes_checked"])

        print(
            f"Execution Time: "
            f"{route_result['time_ms']:.6f} ms"
        )

        print("Route:", route_text)

        print("-" * 65)

    return results


# ==========================================
# 3. SAVE RESULTS TO CSV
# ==========================================

def save_fuzzy_results(results):

    filename = "hasil_eksperimen_fuzzy.csv"

    fieldnames = [

        "case",
        "energy",
        "danger",

        "energy_low",
        "energy_medium",
        "energy_high",

        "danger_low",
        "danger_medium",
        "danger_high",

        "fuzzy_output",
        "priority",
        "target",

        "found",
        "steps",
        "total_cost",
        "nodes_checked",
        "astar_time_ms",
        "route"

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

        writer.writerows(results)

    print("\nCSV SAVED:", filename)


# ==========================================
# 4. PLOT INPUT MEMBERSHIP FUNCTIONS
# ==========================================

def plot_input_membership(
    title,
    filename,
    axis_label
):

    values = list(range(101))

    labels = [
        "rendah",
        "sedang",
        "tinggi"
    ]

    plt.figure(figsize=(9, 5))

    for label in labels:

        membership_values = [

            get_input_membership(value)[label]

            for value in values

        ]

        plt.plot(
            values,
            membership_values,
            label=label.capitalize(),
            linewidth=2
        )

    plt.title(title)

    plt.xlabel(axis_label)

    plt.ylabel("Membership Degree")

    plt.xlim(0, 100)

    plt.ylim(0, 1.05)

    plt.xticks(range(0, 101, 10))

    plt.yticks([
        0, 0.2, 0.4, 0.6, 0.8, 1.0
    ])

    plt.grid(True, alpha=0.3)

    plt.legend()

    plt.tight_layout()

    plt.savefig(
        filename,
        dpi=200,
        bbox_inches="tight"
    )

    print("GRAPH SAVED:", filename)


# ==========================================
# 5. PLOT OUTPUT MEMBERSHIP FUNCTIONS
# ==========================================

def plot_output_membership():

    values = list(range(101))

    labels = [
        "rendah",
        "sedang",
        "tinggi"
    ]

    plt.figure(figsize=(9, 5))

    for label in labels:

        membership_values = [

            get_output_membership(
                label,
                value
            )

            for value in values

        ]

        plt.plot(
            values,
            membership_values,
            label=label.capitalize(),
            linewidth=2
        )

    plt.title("Fuzzy Output Membership Functions")

    plt.xlabel("Safety Priority")

    plt.ylabel("Membership Degree")

    plt.xlim(0, 100)

    plt.ylim(0, 1.05)

    plt.xticks(range(0, 101, 10))

    plt.yticks([
        0, 0.2, 0.4, 0.6, 0.8, 1.0
    ])

    plt.grid(True, alpha=0.3)

    plt.legend()

    plt.tight_layout()

    filename = "grafik_fuzzy_prioritas.png"

    plt.savefig(
        filename,
        dpi=200,
        bbox_inches="tight"
    )

    print("GRAPH SAVED:", filename)


# ==========================================
# 6. COMPARE FUZZY DECISIONS
# ==========================================

def compare_fuzzy_decisions(results):

    print("\n")

    print("=" * 65)

    print(" FUZZY DECISION COMPARISON")

    print("=" * 65)

    targets = set(
        result["target"]
        for result in results
    )

    print("Jumlah kombinasi diuji:", len(results))

    print("Jumlah tujuan berbeda:", len(targets))

    print("Tujuan yang dihasilkan:")

    for target in sorted(targets):

        print("-", target)

    print("\nRINGKASAN:")

    for result in results:

        print(
            f"Energy={result['energy']:3d}, "
            f"Danger={result['danger']:3d} "
            f"-> {result['target']}"
        )

    if len(targets) >= 2:

        print(
            "\nFuzzy berhasil menghasilkan variasi tujuan."
        )

    else:

        print(
            "\nPerlu evaluasi aturan Fuzzy."
        )

    print("=" * 65)


# ==========================================
# 7. MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    # Menjalankan eksperimen
    results = run_fuzzy_experiments()

    # Menyimpan hasil CSV
    save_fuzzy_results(results)

    # Grafik energi
    plot_input_membership(
        "Energy Membership Functions",
        "grafik_fuzzy_energi.png",
        "Energy Level"
    )

    # Grafik bahaya
    plot_input_membership(
        "Danger Membership Functions",
        "grafik_fuzzy_bahaya.png",
        "Danger Level"
    )

    # Grafik output
    plot_output_membership()

    # Membandingkan keputusan Fuzzy
    compare_fuzzy_decisions(results)

    # Menampilkan grafik
    plt.show()

    print("\n")
    print("=" * 65)

    print("ALL FUZZY EXPERIMENTS COMPLETED")

    print("Jumlah pengujian:", len(results))

    print("CSV dan 3 grafik berhasil disimpan.")

    print("=" * 65)
