# Mandelbrot — Parallel Computing with OpenMP

A **C/C++** and **OpenMP** project from the Parallelism (PAR) course at **FIB–UPC**, exploring eight parallelization strategies for Mandelbrot computation. The experiments examine task granularity, load balancing, scalability and static data distribution.

## Task decomposition

| File | Approach |
| --- | --- |
| `mandel-omp-og-tile.c` | Iterative tiling: one task per tile. |
| `mandel-omp-fine-grain.c` | Finer-grained tasks, including tile-border checks and row work. |
| `mandel-omp-leaf.c` | Recursive subdivision with tasks at the leaves. |
| `mandel-omp-leaf-improved.c` | Leaf-based recursion with a task-creation depth cutoff. |
| `mandel-omp-tree.c` | Tasks created throughout the recursion tree. |

### Performance Results

Timings from the PAR Lab 4 experiments:

| Strategy | 1 thread | 32 threads | Speedup |
| --- | ---: | ---: | ---: |
| Iterative tile | 3.520 s | 0.731 s | 4.82× |
| Fine grain | 3.520 s | 0.117 s | 30.15× |
| Recursive leaf | 1.826 s | 1.410 s | 1.29× |
| Improved leaf | 1.817 s | 0.774 s | 2.35× |
| Recursive tree | 1.819 s | 0.097 s | 18.72× |

![Task decomposition speedup](results/task-decomposition-speedup.png)

The **tree** approach had the shortest measured runtime at 32 threads. **Fine grain** achieved the highest relative speedup. Coarse tasks caused load imbalance, while sequential task generation limited the original leaf-based approach.

These are results from the course experiments, **not new measurements**.

## Data decomposition
The second set of implementations assigns pixels directly to OpenMP threads using static data partitioning rather than explicit tasks.

| File | Approach |
| --- | --- |
| `mandel-omp-block-data.cpp` | Contiguous column ranges assigned to each thread. |
| `mandel-omp-cyclic-data.cpp` | Entire rows distributed cyclically across threads. |
| `mandel-omp-block-cyclic-data.cpp` | Blocks of 16 adjacent columns distributed cyclically across threads. |

### Performance Results

| Strategy | 1 thread | 32 threads | Speedup | Efficiency |
| --- | ---: | ---: | ---: | ---: |
| Column blocks | 3.24 s | 0.43 s | 7.53× | 24% |
| Cyclic rows | 3.24 s	 | 0.11 s | 28.26× | 88% |
| Cyclic column blocks | 3.24 s	 | 0.13 s | 24.16× | 76% |

![Data decomposition speedup](results/data-decomposition-speedup.png)

The **cyclic row** implementation achieved the best measured scalability, reaching a speedup of 28.26× and 88% parallel efficiency with 32 threads. The **block-cyclic** approach also scaled well, while contiguous column blocks showed substantially poorer scalability.

These results illustrate how static data partitioning can affect parallel performance. Differences in workload distribution and memory access patterns may contribute to the observed behavior.

## Build and run

The files in `src/` are the course-based implementations of the parallel strategies. They are **not standalone programs**: compiling them requires supporting headers and libraries from the original Mandelbrot environment, including `fake.h`, `mandelbrot-gui.h`, the `stb_image` headers and X11.

## Credits

I implemented the task and data decomposition variants for this assignment, building on Mandelbrot code supplied for the course. The original source comments also credit Wilkinson and Allen's parallel programming examples.
