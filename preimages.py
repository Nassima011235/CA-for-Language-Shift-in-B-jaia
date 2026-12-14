import numpy as np
from itertools import product
import random

def Moore_for_cell(cells, row, col):
    rowN = (row - 1) % cells.shape[0]
    rowS = (row + 1) % cells.shape[0]
    colW = (col - 1) % cells.shape[1]
    colE = (col + 1) % cells.shape[1]
    North = cells[rowN, col]
    South = cells[rowS, col]
    East = cells[row, colE]
    West = cells[row, colW]
    NorthEast = cells[rowN, colE]
    SouthWest = cells[rowS, colW]
    NorthWest = cells[rowN, colW]
    SouthEast = cells[rowS, colE]
    return [North, South, East, West,NorthEast, SouthEast, NorthWest, SouthWest]


def shift(cells, Pz, Pe):
    List = Moore_for_cell(cells, 1, 1)
    sum0 = sum(x // 2 for x in List)
    sum1 = sum(x % 2 for x in List)
    if cells[1, 1] == 0:
        if sum0 < Pz and sum1 < Pe:
            return 0
        elif sum0 < Pz and sum1 >= Pe:
            return 1
        elif sum0 >= Pz and sum1 < Pe:
            return 2
        else:
            return 3
    elif cells[1, 1] == 1:
        return 1 if sum0 < Pz else 3
    elif cells[1, 1] == 2:
        return 2 if sum1 < Pe else 3
    else:
        return 3


def update(Pattern, Pz, Pe):

    motifs = [np.array(m).reshape(3, 3)for m in product([0, 1, 2, 3], repeat=9)]
    Classes = {0: [], 1: [], 2: [], 3: []}
    for motif in motifs:
        valeur = shift(motif, Pz, Pe)
        Classes[valeur].append(motif)
    Lignes = []
    for ligne in Pattern:
        Keep = Classes[ligne[0]]
        for i in range(1, len(ligne)):
            L = Classes[ligne[i]]
            Index = {}
            for motif in L:
                cle = tuple(motif[:, :2].flatten())
                Index.setdefault(cle, []).append(motif)
            NewKeep = []
            for motifListe in Keep:
                cle = tuple(motifListe[:, -2:].flatten())
                for motifL in Index.get(cle, []):
                    concatene = np.concatenate((motifListe, motifL[:, 2:]),axis=1)
                    NewKeep.append(concatene)
            Keep = NewKeep
        Lignes.append(Keep)
    Keep = Lignes[0]
    for i in range(1, len(Lignes)):
        L = Lignes[i]
        Index = {}
        for motif in L:
            cle = tuple(motif[:2, :].flatten())
            Index.setdefault(cle, []).append(motif)
        NewKeep = []
        for motifListe in Keep:
            cle = tuple(motifListe[-2:, :].flatten())
            for motifL in Index.get(cle, []):
                concatene = np.concatenate((motifListe, motifL[2:, :]),axis=0)
                NewKeep.append(concatene)
        Keep = NewKeep

    return Keep

def main(Pattern, Pz, Pe,n):
    for i in range(n):
        Keep = update(Pattern, Pz, Pe)
        if len(Keep) == 0:
            print("Aucun motif disponible.")
            break
        motif = random.choice(Keep)
        print(f"\nIteration {i+1} :")
        print(motif)
        Pattern=motif.tolist()

def mainforallprimage(Pattern, Pz, Pe):
    Liste = update(Pattern, Pz, Pe)
    for i, motif in enumerate(Liste):
        affichage = ' | '.join(' '.join(map(str, ligne)) for ligne in motif)
        print(f"Motif {i+1:6d} : [{affichage}]")
    print(f"\nNombre total de motifs : {len(Liste)}")



Pattern = [[0,0], [0,0]]
main(Pattern, 5, 5, 3)