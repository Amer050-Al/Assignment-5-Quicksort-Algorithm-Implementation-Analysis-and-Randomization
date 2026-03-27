# ==========================================================
# Assignment 5: Quicksort Implementation & Analysis (FIXED)
# ==========================================================

import random
import time
import matplotlib.pyplot as plt
import sys

# Fix recursion depth issue (safety net)
sys.setrecursionlimit(10000)

# ==========================================================
# 1. DETERMINISTIC QUICKSORT
# ==========================================================

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quicksort(arr, low, high):
    """
    Tail-recursive optimized Quicksort
    Prevents recursion overflow
    """
    while low < high:
        pi = partition(arr, low, high)

        # Recurse on smaller partition (CRITICAL FIX)
        if pi - low < high - pi:
            quicksort(arr, low, pi - 1)
            low = pi + 1
        else:
            quicksort(arr, pi + 1, high)
            high = pi - 1


# ==========================================================
# 2. RANDOMIZED QUICKSORT (SAFE VERSION)
# ==========================================================

def randomized_partition(arr, low, high):
    random_index = random.randint(low, high)
    arr[random_index], arr[high] = arr[high], arr[random_index]
    return partition(arr, low, high)


def randomized_quicksort(arr, low, high):
    """
    Also optimized to avoid deep recursion
    """
    while low < high:
        pi = randomized_partition(arr, low, high)

        if pi - low < high - pi:
            randomized_quicksort(arr, low, pi - 1)
            low = pi + 1
        else:
            randomized_quicksort(arr, pi + 1, high)
            high = pi - 1


# ==========================================================
# 3. INPUT GENERATORS
# ==========================================================

def generate_random_array(size):
    return [random.randint(0, 10000) for _ in range(size)]


def generate_sorted_array(size):
    return list(range(size))


def generate_reverse_sorted_array(size):
    return list(range(size, 0, -1))


# ==========================================================
# 4. PERFORMANCE TESTING
# ==========================================================

def measure_time(sort_function, arr):
    start = time.time()
    sort_function(arr, 0, len(arr) - 1)
    end = time.time()
    return end - start


def run_experiment():
    sizes = [100, 500, 1000, 2000, 5000]

    results = {
        "det_random": [],
        "rand_random": [],
        "det_sorted": [],
        "rand_sorted": [],
        "det_reverse": [],
        "rand_reverse": []
    }

    for size in sizes:
        print(f"Testing size: {size}")

        # RANDOM INPUT
        arr1 = generate_random_array(size)
        arr2 = arr1.copy()

        results["det_random"].append(measure_time(quicksort, arr1))
        results["rand_random"].append(measure_time(randomized_quicksort, arr2))

        # SORTED INPUT (worst case for deterministic)
        arr1 = generate_sorted_array(size)
        arr2 = arr1.copy()

        results["det_sorted"].append(measure_time(quicksort, arr1))
        results["rand_sorted"].append(measure_time(randomized_quicksort, arr2))

        # REVERSE SORTED INPUT
        arr1 = generate_reverse_sorted_array(size)
        arr2 = arr1.copy()

        results["det_reverse"].append(measure_time(quicksort, arr1))
        results["rand_reverse"].append(measure_time(randomized_quicksort, arr2))

    return sizes, results


# ==========================================================
# 5. PLOTTING RESULTS
# ==========================================================

def plot_results(sizes, results):
    plt.figure()

    # Random input
    plt.plot(sizes, results["det_random"], label="Deterministic (Random)")
    plt.plot(sizes, results["rand_random"], label="Randomized (Random)")

    # Sorted input
    plt.plot(sizes, results["det_sorted"], linestyle="--", label="Deterministic (Sorted)")
    plt.plot(sizes, results["rand_sorted"], linestyle="--", label="Randomized (Sorted)")

    # Reverse input
    plt.plot(sizes, results["det_reverse"], linestyle=":", label="Deterministic (Reverse)")
    plt.plot(sizes, results["rand_reverse"], linestyle=":", label="Randomized (Reverse)")

    plt.xlabel("Input Size")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Quicksort Performance Comparison")
    plt.legend()
    plt.grid()

    plt.show()


# ==========================================================
# 6. MAIN
# ==========================================================

if __name__ == "__main__":
    sizes, results = run_experiment()
    plot_results(sizes, results)
