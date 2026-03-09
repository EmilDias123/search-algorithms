# Search Algorithms State Transformation Experiment

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Status](https://img.shields.io/badge/Status-Educational-green)

Author: **Yury Sergeevich Cheredinov**

---

# Project Description

This project investigates the performance of different search algorithms when solving a state transformation problem.

The goal of the program is to transform an initial state into its **reversed state** using several algorithmic strategies.

Example:

Initial state

[1,2,3,4,5]

Target state

[5,4,3,2,1]

During the experiment, multiple simulations are executed and the statistical characteristics of the algorithms are calculated.

---

# Implemented Algorithms

The following search strategies are implemented:

| Algorithm | Description |
|--------|--------|
| Beam Search | Random local transformations of the current state |
| Depth Search | Generates all next states and randomly selects one |
| Width Search | Explores all possible states level by level |
| Parallel Search | Processes several states simultaneously |

Each algorithm repeatedly generates new states until the target state is reached.

---

# Mathematical Analysis

For each algorithm the program calculates:

## Mathematical Expectation

μ (mean value)

μ = (1 / N) * Σ hi

Where

- N — number of experiments  
- hi — number of steps required to reach the target state  

---

## Standard Deviation

σ = sqrt( Σ(hi − μ)² / (N − 1) )

This value describes the variability of the algorithm performance.

---

# Experiment Setup

The experiment is performed for the following state sizes:

| State size |
|------|
| 4 |
| 5 |
| 6 |
| 7 |
| 8 |
| 9 |

Initial states:

[1,2,3,4]
[1,2,3,4,5]
[1,2,3,4,5,6]
[1,2,3,4,5,6,7]
[1,2,3,4,5,6,7,8]
[1,2,3,4,5,6,7,8,9]


Each configuration is executed **1200 times**.

---

Description:

- **main.py** — program entry point  
- **beamMain.py** — beam search implementation  
- **depthMain.py** — depth search algorithm  
- **widthMain.py** — width search algorithm  
- **parallelMain.py** — parallel search method  
- **tabulateGraph** — table and graph generation  

---

# Installation

Install required dependencies:

pip install matplotlib tqdm tabulate

---

# Running the Program

Run the program with:


python main.py


The program will:

1. Generate test states
2. Run each algorithm
3. Calculate statistical values
4. Display a table with results
5. Build graphs showing algorithm performance

---

# Output

## Table Output

The program prints a table containing:

- Mean value (μ)
- Standard deviation (σ)

for each algorithm and state size.

<img width="1041" height="410" alt="600 таблица" src="https://github.com/user-attachments/assets/af245692-4ea3-48a0-9159-3380888bc90d" />

---

## Graph Output

The program generates graphs with:

- X axis — state size
- Y axis — algorithm complexity (logarithmic scale)

This allows visual comparison of algorithm performance.

<img width="1920" height="946" alt="600 график" src="https://github.com/user-attachments/assets/141b7129-1202-45ae-8d6c-f7c007605131" />


---

# Technologies Used

- Python 3
- Matplotlib
- tqdm
- tabulate

---

# Purpose of the Project

The purpose of this project is to compare the efficiency of different search algorithms in solving a combinatorial state transformation problem.

The experiments demonstrate how algorithm complexity grows with increasing state size.

---

# Author

Yury Sergeevich Cheredinov


