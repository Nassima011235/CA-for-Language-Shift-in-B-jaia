
import numpy as np
import matplotlib.pyplot as plt

def voisinage(cells):
    voisins = [
        np.roll(cells, (1, 0), axis=(0, 1)),
        np.roll(cells, (-1, 0), axis=(0, 1)),
        np.roll(cells, (0, 1), axis=(0, 1)),
        np.roll(cells, (0, -1), axis=(0, 1)),
        np.roll(cells, (1, 1), axis=(0, 1)),
        np.roll(cells, (1, -1), axis=(0, 1)),
        np.roll(cells, (-1, 1), axis=(0, 1)),
        np.roll(cells, (-1, -1), axis=(0, 1))
    ]

    sum0 = sum(v // 2 for v in voisins)
    sum1 = sum(v % 2 for v in voisins)
    return sum0, sum1


def update(cells, Pz, Pf):
    sum0, sum1 = voisinage(cells)
    new_cells = cells.copy()

    mask = (cells == 0)
    new_cells[mask & (sum0 < Pz) & (sum1 < Pf)] = 0
    new_cells[mask & (sum0 < Pz) & (sum1 >= Pf)] = 1
    new_cells[mask & (sum0 >= Pz) & (sum1 < Pf)] = 2
    new_cells[mask & (sum0 >= Pz) & (sum1 >= Pf)] = 3

    mask = (cells == 1)
    new_cells[mask & (sum0 < Pz)] = 1
    new_cells[mask & (sum0 >= Pz)] = 3

    mask = (cells == 2)
    new_cells[mask & (sum1 < Pf)] = 1
    new_cells[mask & (sum1 >= Pf)] = 3
    return new_cells

def simulation(initial_cells, Pz, Pf, iterations):

    cells = initial_cells.copy()
    proportions = np.zeros((iterations + 1, 6))
    for t in range(iterations + 1):
        proportions[t, 0] = np.mean((cells == 0) | (cells == 2))
        proportions[t, 1] = np.mean((cells == 0) | (cells == 1))
        for state in range(4):
            proportions[t, state + 2] = np.mean(cells == state)
        if t < iterations:
            cells = update(cells, Pz, Pf)
    return proportions


iterations = 100
repetitions = 30
values_Pz = range(10)
values_Pf = range(10)

# Selected parameters for the four-state graph
Pz_selected = 9
Pf_selected = 2

configurations = []
for seed in range(repetitions):
    rng = np.random.default_rng(seed)
    initial_cells = rng.choice( [0, 1, 2, 3],size=(80, 80),p=[0.3619, 0.2516, 0.2262, 0.1603])
    configurations.append(initial_cells)

results = {}
for Pz in values_Pz:
    for Pf in values_Pf:
        simulations = []
        for initial_cells in configurations:
            proportions = simulation( initial_cells, Pz, Pf, iterations)
            simulations.append(proportions)
        results[(Pz, Pf)] = np.array(simulations)

fig, axes = plt.subplots(5, 2, figsize=(15, 20))
axes = axes.flatten()
for i, Pf in enumerate(values_Pf):
    ax = axes[i]
    for Pz in values_Pz:
        mean_values = np.mean(results[(Pz, Pf)][:, :, 0],axis=0)
        ax.plot( range(iterations + 1),mean_values,   label=f"Pz = {Pz}")
    ax.set_title(f"Pf = {Pf}")
    ax.set_xlabel("Iterations")
    ax.set_ylabel("French proportion")
    ax.set_ylim(0, 1)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=7)

plt.suptitle("Temporal evolution of French", fontsize=15)
plt.tight_layout()
plt.show()

fig, axes = plt.subplots(5, 2, figsize=(15, 20))
axes = axes.flatten()
for i, Pz in enumerate(values_Pz):
    ax = axes[i]
    for Pf in values_Pf:
        mean_values = np.mean( results[(Pz, Pf)][:, :, 1], axis=0 )
        ax.plot( range(iterations + 1), mean_values,label=f"Pf = {Pf}")
    ax.set_title(f"Pz = {Pz}")
    ax.set_xlabel("Iterations")
    ax.set_ylabel("Amazigh proportion")
    ax.set_ylim(0, 1)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=7)

plt.suptitle("Temporal evolution of Amazigh", fontsize=15)
plt.tight_layout()
plt.show()



matrix_french = np.zeros((10, 10))
matrix_amazigh = np.zeros((10, 10))

for Pz in values_Pz:
    for Pf in values_Pf:

        final_french = results[(Pz, Pf)][:, -1, 0]
        final_amazigh = results[(Pz, Pf)][:, -1, 1]

        matrix_french[Pz, Pf] = np.mean(final_french)
        matrix_amazigh[Pz, Pf] = np.mean(final_amazigh)


plt.figure(figsize=(8, 6))
plt.imshow(
    matrix_french,
    origin="lower",
    aspect="auto",
    cmap="viridis",
    extent=[-0.5, 9.5, -0.5, 9.5],
    vmin=0,
    vmax=1
)

plt.colorbar(label="Final French proportion")
plt.xlabel("$P_f$")
plt.ylabel("$P_z$")
plt.xticks(range(10))
plt.yticks(range(10))
plt.title("Final proportion of French")
plt.tight_layout()
plt.show()



plt.figure(figsize=(8, 6))
plt.imshow(
    matrix_amazigh,
    origin="lower",
    aspect="auto",
    cmap="viridis",
    extent=[-0.5, 9.5, -0.5, 9.5],
    vmin=0,
    vmax=1
)

plt.colorbar(label="Final Amazigh proportion")
plt.xlabel("$P_f$")
plt.ylabel("$P_z$")
plt.xticks(range(10))
plt.yticks(range(10))
plt.title("Final proportion of Amazigh")

plt.tight_layout()
plt.show()



mean_states = np.mean(results[(Pz_selected, Pf_selected)][:, :, 2:6],axis=0
)

plt.figure(figsize=(10, 6))

for state in range(4):

    plt.plot(
        range(iterations + 1),
        mean_states[:, state],
        linewidth=2,
        label=f"State {state}"
    )

plt.xlabel("Iterations")
plt.ylabel("Average proportion")

plt.title(
    f"Temporal evolution of the four states "
    f"($P_z={Pz_selected}, P_f={Pf_selected}$)"
)

plt.xlim(0, iterations)
plt.ylim(0, 1)
plt.xticks(np.arange(0, iterations + 1, 10))
plt.grid(alpha=0.3)
plt.legend()

plt.tight_layout()

plt.savefig(
    "four_states_temporal_evolution.png",
    dpi=300
)

plt.show()
