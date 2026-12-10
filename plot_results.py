from pathlib import Path
import matplotlib.pyplot as plt

# Task decomposition
task_threads = [1, 4, 8, 12, 16, 32]

task_times = {
    "Iterative tile": [3.519693, 1.036607, 0.743339, 0.731348, 0.731972, 0.730889],
    "Fine grain": [3.519708, 0.883943, 0.444265, 0.298237, 0.225546, 0.116757],
    "Recursive leaf": [1.825614, 1.405823, 1.407119, 1.407078, 1.408237, 1.410292],
    "Improved leaf": [1.816576, 0.772173, 0.772773, 0.772774, 0.773238, 0.773722],
    "Recursive tree": [1.819458, 0.473454, 0.255397, 0.183163, 0.149059, 0.097207]
}

# Data decomposition
data_threads = [1, 2, 4, 8, 12, 16, 20, 24, 28, 32]

data_speedups = {
    "Column blocks": [1.00, 1.24, 1.47, 2.25, 3.20, 4.32, 5.18, 5.76, 6.53, 7.53],
    "Cyclic rows": [1.00, 1.99, 3.96, 7.81, 11.55, 15.13, 18.66, 21.95, 25.21, 28.26],
    "Cyclic column blocks": [1.00, 1.99, 3.94, 7.69, 11.36, 14.44, 17.74, 20.97, 23.40, 24.16]
}

def calculate_speedup(times):
    return [times[0] / time for time in times]
    
task_speedups = {
    name: calculate_speedup(times)
    for name, times in task_times.items()
}

def plot_speedup(threads, speedups, title, filename):
    fig, ax = plt.subplots(figsize=(9, 5))

    ax.plot([0, max(threads)], [0, max(threads)], linestyle="--", color="gray", label="Ideal speedup")

    for name, values in speedups.items():
        ax.plot(threads, values, marker="o", markersize=4, linewidth=2, label=name)

    ax.set_xlabel("Number of threads")
    ax.set_ylabel("Speedup")
    ax.set_title(title)

    ax.set_xlim(0, 33)
    ax.set_ylim(0, 33)
    ax.set_xticks(threads)
    ax.set_yticks(range(0, 33, 4))

    ax.grid(True, linestyle="--", alpha=0.25)
    ax.legend(loc="upper left")

    fig.tight_layout()

    fig.savefig(filename, dpi=300, facecolor="white")

    plt.close(fig)

results_dir = Path(__file__).resolve().parent / "results"
results_dir.mkdir(exist_ok=True)

plot_speedup(task_threads, task_speedups, "Task Decomposition — Parallel Speedup", results_dir / "task-decomposition-speedup.png")

plot_speedup(data_threads, data_speedups, "Data Decomposition — Parallel Speedup", results_dir / "data-decomposition-speedup.png")