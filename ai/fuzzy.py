
# ==========================================
# FUZZY LOGIC - ZOMBIE ESCAPE
# Method: Mamdani
# ==========================================

from config import POINT_NAMES


# ==========================================
# 1. MEMBERSHIP FUNCTIONS
# ==========================================

def triangular(x, a, b, c):

    if x <= a or x >= c:
        return 0.0

    if x == b:
        return 1.0

    if x < b:
        return (x - a) / (b - a)

    return (c - x) / (c - b)


def trapezoidal(x, a, b, c, d):

    if x < a or x > d:
        return 0.0

    if b <= x <= c:
        return 1.0

    if a <= x < b:
        return (x - a) / (b - a)

    if c < x <= d:
        return (d - x) / (d - c)

    return 0.0


# ==========================================
# 2. INPUT MEMBERSHIP
# ==========================================

def get_input_membership(value):

    return {
        "rendah": trapezoidal(
            value, 0, 0, 25, 50
        ),

        "sedang": triangular(
            value, 25, 50, 75
        ),

        "tinggi": trapezoidal(
            value, 50, 75, 100, 100
        )
    }


# ==========================================
# 3. OUTPUT MEMBERSHIP
# ==========================================

def get_output_membership(label, value):

    if label == "rendah":

        return trapezoidal(
            value, 0, 0, 25, 50
        )

    elif label == "sedang":

        return triangular(
            value, 25, 50, 75
        )

    elif label == "tinggi":

        return trapezoidal(
            value, 50, 75, 100, 100
        )

    return 0.0


# ==========================================
# 4. FUZZY RULES
# ==========================================

# Format:
# (Energi, Bahaya, Output Prioritas)

RULES = [

    # Energi rendah
    ("rendah", "rendah", "sedang"),
    ("rendah", "sedang", "tinggi"),
    ("rendah", "tinggi", "tinggi"),

    # Energi sedang
    ("sedang", "rendah", "rendah"),
    ("sedang", "sedang", "sedang"),
    ("sedang", "tinggi", "tinggi"),

    # Energi tinggi
    ("tinggi", "rendah", "rendah"),
    ("tinggi", "sedang", "sedang"),
    ("tinggi", "tinggi", "tinggi")
]


# ==========================================
# 5. FUZZY INFERENCE - MAMDANI
# ==========================================

def fuzzy_inference(energy, danger):

    # Membatasi nilai input 0 sampai 100
    energy = max(0.0, min(100.0, float(energy)))

    danger = max(0.0, min(100.0, float(danger)))

    # Fuzzifikasi input energi dan bahaya
    energy_membership = get_input_membership(energy)

    danger_membership = get_input_membership(danger)

    # Semesta output
    universe = range(101)

    # Menyimpan hasil agregasi
    aggregated = {
        value: 0.0
        for value in universe
    }

    # ======================================
    # RULE EVALUATION
    # ======================================

    for energy_set, danger_set, output_set in RULES:

        # Operator AND menggunakan MIN
        activation = min(
            energy_membership[energy_set],
            danger_membership[danger_set]
        )

        # Implikasi dan agregasi Mamdani
        for value in universe:

            output_degree = get_output_membership(
                output_set,
                value
            )

            clipped_degree = min(
                activation,
                output_degree
            )

            aggregated[value] = max(
                aggregated[value],
                clipped_degree
            )

    # ======================================
    # DEFUZZIFICATION - CENTROID
    # ======================================

    numerator = sum(
        value * degree
        for value, degree in aggregated.items()
    )

    denominator = sum(
        aggregated.values()
    )

    if denominator == 0:

        crisp_output = 0.0

    else:

        crisp_output = numerator / denominator

    # ======================================
    # 6. CLASSIFY PRIORITY
    # ======================================

    if crisp_output < 40:

        priority = "rendah"

        target_key = "F"

    elif crisp_output < 70:

        priority = "sedang"

        target_key = "M"

    else:

        priority = "tinggi"

        target_key = "H"

    # ======================================
    # 7. RETURN FUZZY RESULT
    # ======================================

    return {

        "energy": energy,

        "danger": danger,

        "output": crisp_output,

        "priority": priority,

        "target_key": target_key,

        "target_name": POINT_NAMES[target_key],

        "energy_membership": energy_membership,

        "danger_membership": danger_membership

    }


# ==========================================
# 8. TEST FUZZY INFERENCE
# ==========================================

if __name__ == "__main__":

    test_cases = [
        (90, 10),
        (20, 90),
        (50, 50),
        (0, 0),
        (100, 100)
    ]

    print("\n========== FUZZY TEST ==========")

    for energy, danger in test_cases:

        result = fuzzy_inference(
            energy,
            danger
        )

        print(
            f"\nEnergy: {energy}"
        )

        print(
            f"Danger: {danger}"
        )

        print(
            f"Priority: {result['priority']}"
        )

        print(
            f"Fuzzy Output: {result['output']:.2f}"
        )

        print(
            f"Selected Target: {result['target_name']}"
        )

    print("\n================================")
