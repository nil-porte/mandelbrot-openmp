# Mandelbrot — OpenMP Task Decomposition

A **C/OpenMP** project from the Parallelism (PAR) course at **FIB–UPC**, comparing five ways to decompose Mandelbrot computation into tasks.

## Strategies

| File | Approach |
| --- | --- |
| `mandel-omp-og-tile.c` | Iterative tiling: one task per tile. |
| `mandel-omp-fine-grain.c` | Finer-grained tasks, including tile-border checks and row work. |
| `mandel-omp-leaf.c` | Recursive subdivision with tasks at the leaves. |
| `mandel-omp-leaf-improved.c` | Leaf-based recursion with a task-creation depth cutoff. |
| `mandel-omp-tree.c` | Tasks created throughout the recursion tree. |

## Performance Results

The following timings come from the **PAR Lab 4 experiments**, comparing the Mandelbrot computation with 1 and 32 threads:

| Strategy | 1 thread | 32 threads | Speedup |
| --- | ---: | ---: | ---: |
| Iterative tile | 3.520 s | 0.731 s | 4.82× |
| Fine grain | 3.520 s | 0.117 s | 30.15× |
| Recursive leaf | 1.826 s | 1.410 s | 1.29× |
| Improved leaf | 1.817 s | 0.774 s | 2.35× |
| Recursive tree | 1.819 s | 0.097 s | 18.72× |

The **tree** approach had the shortest measured runtime at 32 threads. **Fine grain** achieved the highest relative speedup. Coarse tasks caused load imbalance, while sequential task generation limited the original leaf-based approach.

These are results from the course experiments, **not new measurements**.

## Build and run

The files in `src/` are the course-based implementations of the parallel strategies. They are **not standalone programs**: compiling them requires supporting headers and libraries from the original Mandelbrot environment, including `fake.h`, `mandelbrot-gui.h`, the `stb_image` headers and X11.

## Credits

I implemented the task decomposition variants for this assignment, building on Mandelbrot code supplied for the course. The original source comments also credit Wilkinson and Allen's parallel programming examples.
