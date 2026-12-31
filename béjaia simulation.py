import numpy as np
import cv2
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import random
img = cv2.imread("Bejaia.jpg")
height, width = img.shape[:2]
img2 = img.reshape((-1, 3)).astype(np.float32)
criteria = (
    cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER,
    10,
    1.0
)
ret, labels, centers = cv2.kmeans(
    img2,
    2,
    None,
    criteria,
    10,
    cv2.KMEANS_PP_CENTERS
)
centers = np.uint8(centers)
cluster = labels.reshape((height, width))
#print("Centres des clusters (BGR) :")
#print(centers)
blue_scores = (
    centers[:, 0].astype(float)
    - centers[:, 2].astype(float)
)
sea_cluster = np.argmax(blue_scores)
#print("Cluster de la mer :", sea_cluster)

A = np.full((height, width), 4, dtype=np.int8)
states = [0, 1, 2, 3]
probabilities = [
    0.3619,
    0.2516,
    0.2262,
    0.1603
]
random.seed(42)
for j in range(height):
    for i in range(width):
        if cluster[j, i] == sea_cluster:
            A[j, i] = random.choices(
                states,
                weights=probabilities,
                k=1
            )[0]

colors = {
    0: [255, 255, 0],   # Jaune
    1: [255, 0, 0],     # Rouge
    2: [0, 0, 255],     # Bleu
    3: [0, 0, 0],       # Noir
    4: [255, 255, 255]  # Blanc (mer)
}

def create_image(configuration):
    result = np.zeros(
        (configuration.shape[0],
         configuration.shape[1], 3),
        dtype=np.uint8
    )
    for state, color in colors.items():
        result[configuration == state] = color
    return result

initial_image = create_image(A)
cv2.imwrite(
    "Bejaia_entree.jpg",
    cv2.cvtColor(initial_image, cv2.COLOR_RGB2BGR)
)

Pe = 9
Pz = 9
n = 1

for iteration in range(n):
    A_new = A.copy()
    for j in range(height):
        for i in range(width):
            if A[j, i] == 4:
                continue
            north = A[(j - 1) % height, i]
            south = A[(j + 1) % height, i]
            west = A[j, (i - 1) % width]
            east = A[j, (i + 1) % width]
            neighbours = [north, south, west, east]
            sum0 = sum(
                x // 2 for x in neighbours if x != 4
            )
            sum1 = sum(
                x - x // 2 for x in neighbours if x != 4
            )
            if A[j, i] == 0:
                if sum0 >= Pz and sum1 >= Pe:
                    A_new[j, i] = 3
                elif sum0 >= Pz and sum1 < Pe:
                    A_new[j, i] = 2
                elif sum0 < Pz and sum1 >= Pe:
                    A_new[j, i] = 1
            elif A[j, i] == 1:
                if sum0 >= Pz:
                    A_new[j, i] = 3
            elif A[j, i] == 2:
                if sum1 >= Pe:
                    A_new[j, i] = 3
    A = A_new.copy()
    print("Itération", iteration + 1, "terminée")






land = (A != 4)
total_land = np.sum(land)
proportions = []
for state in range(4):
    proportion = np.sum(A == state) / total_land * 100
    proportions.append(proportion)


final_image = create_image(A)
legend = [
    mpatches.Patch(color="yellow", label="State 0"),
    mpatches.Patch(color="red", label="State 1"),
    mpatches.Patch(color="blue", label="State 2"),
    mpatches.Patch(color="black", label="State 3")
]

fig, ax = plt.subplots(figsize=(10, 8))
ax.imshow(final_image)
ax.legend(
    handles=legend,
    prop={"size": 12},
    loc="upper right"
)


percentage_text = (
    "Final proportions\n"
    f"State 0: {proportions[0]:.2f}%\n"
    f"State 1: {proportions[1]:.2f}%\n"
    f"State 2: {proportions[2]:.2f}%\n"
    f"State 3: {proportions[3]:.2f}%"
)


ax.text(
    0.5, 0.02,
    percentage_text,
    transform=ax.transAxes,
    fontsize=10,
    verticalalignment="bottom",
    horizontalalignment="left",
    color="black",
    bbox=dict(
        facecolor="white",
        edgecolor="black",
        alpha=0.9,
        boxstyle="round,pad=0.5"
    )
)

#ax.set_title("Language Shift in Béjaïa")
ax.axis("off")

plt.tight_layout()

plt.savefig(
    "resultat_shift.jpg",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
