
import random
import time
from collections import defaultdict

RADIUS = 1.0


def generate_particles(n):
    random.seed(532)
    return [(random.uniform(0, 100),
             random.uniform(0, 100))
            for _ in range(n)]


def brute_force(particles):
    collisions = 0
    comparisons = 0

    for i, (x1, y1) in enumerate(particles):
        for j in range(i + 1, len(particles)):
            x2, y2 = particles[j]
            comparisons += 1

            if (x1-x2)**2 + (y1-y2)**2 <= RADIUS**2:
                collisions += 1

    return collisions, comparisons


def spatial_partitioning(particles):
    grid = defaultdict(list)
    collisions = 0
    comparisons = 0

    for x1, y1 in particles:
        cx = int(x1 // RADIUS)
        cy = int(y1 // RADIUS)

        # Search current and neighboring cells
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for x2, y2 in grid.get(
                    (cx + dx, cy + dy), []
                ):
                    comparisons += 1

                    if (x1-x2)**2 + (y1-y2)**2 <= RADIUS**2:
                        collisions += 1

        grid[(cx, cy)].append((x1, y1))

    return collisions, comparisons


def benchmark(n):
    particles = generate_particles(n)

    start = time.perf_counter()
    baseline = brute_force(particles)
    baseline_time = time.perf_counter() - start

    start = time.perf_counter()
    optimized = spatial_partitioning(particles)
    optimized_time = time.perf_counter() - start

    print(f"\nParticles: {n}")
    print(f"Baseline time: {baseline_time:.6f} seconds")
    print(f"Optimized time: {optimized_time:.6f} seconds")
    print(f"Baseline comparisons: {baseline[1]:,}")
    print(f"Optimized comparisons: {optimized[1]:,}")
    print(f"Speedup: {baseline_time / optimized_time:.2f}x")
    print(f"Collisions detected: {optimized[0]}")
    print(f"Correctness verified: {baseline[0] == optimized[0]}")


if __name__ == "__main__":
    for n in [1000, 2000, 5000, 10000]:
        benchmark(n)
