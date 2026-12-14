# Cellular Automaton Model for Language Shift in Béjaïa

This repository contains a Python implementation of a two-dimensional cellular automaton designed to model language shift in Béjaïa, Algeria.

## Overview

Language shift is influenced by various social and contextual factors, including interactions within an individual's immediate social environment. Cellular automata provide a natural framework for modelling such local interactions.

The model considers four linguistic states. Each cell represents an individual and is characterized by a pair `(m,n)`, where:

- `m` indicates the primary language:
  - `m = 0`: Amazigh
  - `m = 1`: Algerian Arabic

- `n` indicates the secondary language:
  - `n = 0`: French
  - `n = 1`: English

Thus, the four possible states are:

| State | Primary language | Secondary language | Code |
|------:|------------------|--------------------|-----:|
| `00` | Amazigh | French | 0 |
| `01` | Amazigh | English | 1 |
| `10` | Algerian Arabic | French | 2 |
| `11` | Algerian Arabic | English | 3 |

## Cellular Automaton

The automaton is defined on a two-dimensional grid using the Moore neighbourhood of order 1. Each cell interacts with its eight neighbours and itself, giving a total of nine cells.

For each cell, two neighbourhood sums are computed:

- `Σ₀`: the sum of the coefficients corresponding to `n`;
- `Σ₁`: the sum of the coefficients corresponding to `m`.

Since each coefficient is either 0 or 1,

\[
0 \leq \Sigma_0,\Sigma_1 \leq 9.
\]

Two parameters control the linguistic dynamics:

- `P_z`: threshold associated with the primary-language component;
- `P_f`: threshold associated with the secondary-language component.

Both parameters take values in

\[
P_z,P_f\in\{0,1,\ldots,9\}.
\]

## Numerical Experiments

The repository includes three types of Python codes:

### 1. Cellular Automaton Simulation

The main simulation code implements the cellular automaton and allows the user to study the spatial evolution of the four linguistic states for different parameter values.

### 2. Parameter Sensitivity Analysis

A dedicated Python code performs a two-parameter sensitivity analysis by varying \(P_z\) and \(P_f\) independently over the set \(\{0,1,\ldots,9\}\).

For each parameter pair, several simulations are performed using the same set of randomly generated initial configurations. The results are averaged to assess the influence of the parameters on the model.

The code produces heatmaps showing the average final proportions of:

- Amazigh-associated states (states `0` and `1`);
- French-associated states (states `0` and `2`).

### 3. Temporal Evolution of the Linguistic States

Another Python code investigates the temporal evolution of the model.

It records the proportions of the four states at each iteration and computes their average over several independent simulations. This makes it possible to analyse how the four linguistic combinations evolve over time under different parameter settings.

The code also generates temporal plots of the aggregated Amazigh-associated and French-associated proportions, as well as plots showing the individual evolution of the four states for selected parameter pairs.

## Initial Configuration: Béjaïa Case Study

For the Béjaïa case study, the initial distribution of the four states is based on the following percentages:

| State | Percentage |
|------:|-----------:|
| `0` | 36.19% |
| `1` | 25.16% |
| `2` | 22.62% |
| `3` | 16.03% |

These percentages represent the proportions of the four model states used to initialize the cellular automaton for the Béjaïa city case study.

## Requirements and Environment

The codes are written in Python and use NumPy and Matplotlib for numerical computations and visualisation.

The code was primarily developed and tested using **Spyder**. The versions available in this repository are provided for reproducibility and may be adapted to other Python environments.
