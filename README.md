# Star Network Graph Generator & Visualizer

**Group Project | Data Structures & Algorithms / Graph Theory**

---

## 📋 Project Overview

This project consists of **three Python scripts** that work together to:

1. Generate two different types of datasets (`Dataset1` and `Dataset2`).
2. Create a **3D star network graph** with 20 stars, exactly 54 edges, random coordinates, weights, and profits.
3. Visualize the complete 3D graph using `matplotlib` and `networkx`.

The project uses the **sum of group members' student IDs** as a random seed to ensure reproducibility.

---

## 👥 Group Members

| Name                          | Student ID    |
|-------------------------------|---------------|
| Lam Zi Foong (Leader)         | 1221303175    |
| Tan Hong Han                  | 1211105217    |
| Wong Tek Ken                  | 1221305247    |

---

## 📁 Files & Their Purpose

| File            | Description |
|-----------------|-----------|
| `Dataset1.py`   | Generates 6 sorted datasets of random numbers (sizes: 100, 1K, 10K, 100K, 500K, 1M) using digits from Wong Tek Ken's ID. Saved in `dataset1/` folder. |
| `Dataset2.py`   | Generates the **Star Network** (20 stars in 3D space, exactly 54 edges, weights & profits). Saves `stars.csv`, `edges.csv`, and `adjacency_list.csv` in `dataset2/` folder. |
| `Star.py`       | Reads the generated star data and displays the **interactive 3D graph visualization**. |

---

## 🛠️ Prerequisites

- **Python 3.x**
- Required libraries:
  ```bash
  pip install numpy networkx matplotlib

## ▶️ How to Run
### Step 1: Generate the Datasets
Run these scripts in order:
Bashpython Dataset1.py
python Dataset2.py

Dataset1.py → Creates folder dataset1/ with 6 .txt files
Dataset2.py → Creates folder dataset2/ with 3 .csv files + prints the 3D graph

### Step 2: Visualize the Star Network
Bashpython Star.py
This will open a 3D matplotlib window showing all 20 stars and their connections.

## 📂 Project Structure (After Running)
textStar-Network-Project/
├── Dataset1.py
├── Dataset2.py
├── Star.py
├── dataset1/
│   ├── dataset_100.txt
│   ├── dataset_1000.txt
│   ├── dataset_10000.txt
│   ├── dataset_100000.txt
│   ├── dataset_500000.txt
│   └── dataset_1000000.txt
├── dataset2/
│   ├── stars.csv
│   ├── edges.csv
│   └── adjacency_list.csv
└── README.md

## ✨ Key Features

Reproducible randomness using sum of group IDs as seed
Unique digit constraint — all generated numbers only use digits from the group leader’s ID
Graph constraints:
Exactly 20 stars (nodes)
Exactly 54 edges
Every star has minimum 3 connections

3D coordinates, weights, and profits for each star
Full adjacency matrix and adjacency list generated
Clean 3D visualization with legend


## 📊 Sample Output (Dataset2)

20 stars named Star A to Star T
Random coordinates (x, y, z) using allowed digits
Random weights & profits (no zero)
Exactly 54 undirected edges
Distance calculated for every edge


## 🧪 Notes

Running Dataset2.py will automatically display the 3D graph.
You can re-run any script — data will be overwritten with the same values (due to fixed seed).
Star.py can be run independently after Dataset2.py has been executed once.
