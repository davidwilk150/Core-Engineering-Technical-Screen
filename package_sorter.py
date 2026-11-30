"""
Package sorter for a robotic arm.

STANDARD: not bulky and not heavy
SPECIAL:  bulky or heavy (but not both)
REJECTED: bulky and heavy
"""

BULKY_VOLUME = 1_000_000  # cm³
BULKY_DIMENSION = 150     # cm
HEAVY_MASS = 20           # kg


def is_bulky(width, height, length):
    volume = width * height * length
    return volume >= BULKY_VOLUME or max(width, height, length) >= BULKY_DIMENSION


def is_heavy(mass):
    return mass >= HEAVY_MASS


def sort(width, height, length, mass):
    """Return the stack name for a package (dimensions in cm, mass in kg)."""
    if min(width, height, length, mass) < 0:
        raise ValueError("Dimensions and mass must be non-negative")

    bulky = is_bulky(width, height, length)
    heavy = is_heavy(mass)

    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"


def run_tests():
    test_cases = [
        # (width, height, length, mass, expected)
        (10, 10, 10, 5, "STANDARD"),
        (100, 100, 100, 5, "SPECIAL"),    # volume exactly 1,000,000
        (99, 100, 100, 5, "STANDARD"),    # volume just under the limit
        (150, 1, 1, 1, "SPECIAL"),        # one dimension hits 150
        (10, 10, 10, 20, "SPECIAL"),      # mass exactly 20
        (10, 10, 10, 19.9, "STANDARD"),   # mass just under the limit
        (200, 200, 200, 25, "REJECTED"),  # bulky and heavy
        (0, 0, 0, 0, "STANDARD"),
    ]

    passed = 0
    for width, height, length, mass, expected in test_cases:
        result = sort(width, height, length, mass)
        status = "PASS" if result == expected else "FAIL"
        if status == "PASS":
            passed += 1
        print(f"{status}: sort({width}, {height}, {length}, {mass}) -> {result} (expected {expected})")

    print(f"\n{passed}/{len(test_cases)} tests passed")


if __name__ == "__main__":
    run_tests()
