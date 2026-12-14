
import numpy as np
import matplotlib.pyplot as plt

L = 80
iterations = 100
repetitions = 30
Pz = 6
Pf = 3
probabilities = [0.3619, 0.2516, 0.2262, 0.1603]
states = [0, 1, 2, 3]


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


# =====================================================
# 3. UPDATE RULE
# =====================================================

def update(cells, Pz, Pf):

    sum0, sum1 = voisinage(cells)

    new_cells = cells.copy()

    # State 0
    mask = (cells == 0)

    new_cells[mask & (sum0 < Pz) & (sum1 < Pf)] = 0
    new_cells[mask & (sum0 < Pz) & (sum1 >= Pf)] = 1
    new_cells[mask & (sum0 >= Pz) & (sum1 < Pf)] = 2
    new_cells[mask & (sum0 >= Pz) & (sum1 >= Pf)] = 3

    # State 1
    mask = (cells == 1)

    new_cells[mask & (sum0 < Pz)] = 1
    new_cells[mask & (sum0 >= Pz)] = 3

    # State 2
    mask = (cells == 2)

    new_cells[mask & (sum1 < Pf)] = 1
    new_cells[mask & (sum1 >= Pf)] = 3

    # State 3 remains unchanged

    return new_cells


# =====================================================
# 4. GENERATE 30 INITIAL CONFIGURATIONS
# =====================================================

configurations = []

for seed in range(repetitions):

    rng = np.random.default_rng(seed)

    initial_cells = rng.choice(
        states,
        size=(L, L),
        p=probabilities
    )

    configurations.append(initial_cells)


# =====================================================
# 5. SIMULATIONS
# =====================================================

# results[simulation, iteration, state]
results = np.zeros((repetitions, iterations + 1, 4))

for r in range(repetitions):

    cells = configurations[r].copy()

    for t in range(iterations + 1):

        # Calculate the proportion of each state
        for state in states:
            results[r, t, state] = np.mean(cells == state)

        # Update the configuration
        if t < iterations:
            cells = update(cells, Pz, Pf)


# =====================================================
# 6. AVERAGE OVER THE 30 SIMULATIONS
# =====================================================

mean_results = np.mean(results, axis=0)

# Standard deviation (optional, for variability analysis)
std_results = np.std(results, axis=0)


# =====================================================
# 7. PLOT THE FOUR TEMPORAL EVOLUTIONS
# =====================================================

plt.figure(figsize=(10, 6))

for state in states:

    plt.plot(
        range(iterations + 1),
        mean_results[:, state],
        linewidth=2,
        label=f"State {state}"
    )

plt.xlabel("Iterations", fontsize=12)
plt.ylabel("Average proportion", fontsize=12)

plt.title(
    f"Temporal evolution of the four states "
    f"($P_z={Pz}$, $P_f={Pf}$)",
    fontsize=13
)

plt.xlim(0, iterations)
plt.ylim(0, 1)

plt.xticks(np.arange(0, iterations + 1, 10))
plt.grid(alpha=0.3)

plt.legend(title="Language combinations")

plt.tight_layout()
plt.savefig("four_states_temporal_evolution.png", dpi=300)
plt.show()


# =====================================================
# 8. PRINT FINAL AVERAGE PROPORTIONS
# =====================================================

print("\nAverage proportions after 100 iterations:")

for state in states:

    final_mean = mean_results[-1, state]
    final_std = std_results[-1, state]

    print(
        f"State {state}: "
        f"{final_mean * 100:.2f}% "
        f"(standard deviation: {final_std * 100:.2f}%)"
    )

print(
    "\nSum of final proportions:",
    np.sum(mean_results[-1])
)
