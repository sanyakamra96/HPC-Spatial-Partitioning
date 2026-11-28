
# HPC Spatial Partitioning

## Overview
This project demonstrates data structure optimization in High-Performance Computing (HPC) using spatial partitioning for efficient particle collision detection in Python.

## Implementation
Two approaches are compared:

- Brute Force: Compares every pair of particles.
- Spatial Partitioning: Uses a hash-based grid to compare particles within the same and neighboring cells, reducing unnecessary computations.

## How to Run

```bash
python3 collision_detection.py
```

No external libraries are required.

## Experimental Environment

- Processor: Apple M4
- Architecture: ARM64
- Python: 3.14.5
- Random Seed: 532

## Performance Results

| Particles | Baseline (s) | Optimized (s) | Speedup |
|---|---:|---:|---:|
| 1,000 | 0.043339 | 0.000758 | 57.21x |
| 2,000 | 0.166875 | 0.001750 | 95.37x |
| 5,000 | 1.107062 | 0.005821 | 190.17x |
| 10,000 | 4.246658 | 0.013248 | 320.55x |

## Conclusion

Spatial partitioning achieved a maximum speedup of 320.55x and reduced particle comparisons by approximately 99.91% for 10,000 particles. Both implementations produced identical collision counts across all tested datasets.

Performance depends on particle distribution and cell occupancy.

## Research Reference

[An Empirical Study of High Performance Computing (HPC) Performance Bugs](https://foyzulhassan.github.io/files/MSR23_HPC.pdf)

## Author

Sanya Kamra

University of the Cumberlands

MSCS-532-M70 - Algorithms and Data Structures

Fall 2026
