import random
import math
import networkx as nx
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import csv
import os

# Sum of other group members' ID numbers
group_id = [1221303175, 1211105217, 1211101961]
random_seed = sum(group_id)
print("Sum of ID is " + str(random_seed))
random.seed(random_seed)

def extract_digits(id_number):#Extract unique digits from the group leader's ID.
    return sorted(set(int(digit) for digit in str(id_number)))

def generate_random_number(digits, allow_zero=True):#Generate a random number between 0 and 999 using specified digits.
    if not allow_zero:
        digits = [digit for digit in digits if digit != 0]  # Ensure no zero digits are used
    return int(''.join(str(np.random.choice(digits)) for _ in range(np.random.randint(1, 4))))

# Extract allowed digits
allowed_digits = extract_digits(random_seed)

# Generate star names
star_names = [f"Star {chr(i)}" for i in range(65, 85)]  # Generates Star A to Star T

# Generate random coordinates, weights, and profits for each star using allowed digits
stars = []
for name in star_names:
    x = generate_random_number(allowed_digits)
    y = generate_random_number(allowed_digits)
    z = generate_random_number(allowed_digits)
    weight = generate_random_number(allowed_digits,allow_zero=False)
    profit = generate_random_number(allowed_digits,allow_zero=False)
    stars.append((name, x, y, z, weight, profit))

# Create a graph and ensure each star connects to at least 3 other stars
G = nx.Graph()
for star in stars:
    G.add_node(star[0], pos=(star[1], star[2], star[3]), weight=star[4], profit=star[5])

# Add edges ensuring each star has at least 3 connections
for star in stars:
    connections = set(G.neighbors(star[0]))
    while len(connections) < 3:
        potential_star = random.choice(stars)[0]
        if potential_star != star[0] and potential_star not in connections:
            G.add_edge(star[0], potential_star)
            connections.add(potential_star)

# Add random edges to meet the 54 edges requirement if needed
while len(G.edges) < 54:
    star1, star2 = random.sample(stars, 2)
    if not G.has_edge(star1[0], star2[0]):
        G.add_edge(star1[0], star2[0])

# Ensure there are exactly 54 edges by removing random edges if there are more than 54
while len(G.edges) > 54:
    G.remove_edge(*random.choice(list(G.edges)))

# Calculate distances between connected stars
for edge in G.edges:
    star1 = next(star for star in stars if star[0] == edge[0])
    star2 = next(star for star in stars if star[0] == edge[1])
    distance = math.sqrt((star2[1] - star1[1])**2 + (star2[2] - star1[2])**2 + (star2[3] - star1[3])**2)
    G.edges[edge]['distance'] = distance

# Create directory if it does not exist
if not os.path.exists('dataset2'):
    os.makedirs('dataset2')

# Write star data to CSV
with open('dataset2/stars.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "x", "y", "z", "weight", "profit"])
    for star in stars:
        writer.writerow(star)

# Write edge data to CSV
with open('dataset2/edges.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Star 1", "Star 2", "Distance"])
    for edge in G.edges:
        distance = G.edges[edge]['distance']
        writer.writerow([edge[0], edge[1], distance])

# Create adjacency list
adj_list = {star[0]: list(G.neighbors(star[0])) for star in stars}

# Write adjacency list to CSV
with open('dataset2/adjacency_list.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Star", "Neighbors"])
    for star, neighbors in adj_list.items():
        writer.writerow([star, ', '.join(neighbors)])

# Get sorted list of star names
star_names_sorted = sorted([star[0] for star in stars])

# Initialize adjacency matrix with zeros
adj_matrix = [[0] * len(star_names_sorted) for _ in range(len(star_names_sorted))]

# Populate adjacency matrix with edge distances
for edge in G.edges:
    star1_idx = star_names_sorted.index(edge[0])
    star2_idx = star_names_sorted.index(edge[1])
    distance = G.edges[edge]['distance']
    adj_matrix[star1_idx][star2_idx] = distance
    adj_matrix[star2_idx][star1_idx] = distance  

# Draw the graph
pos = nx.get_node_attributes(G, 'pos')
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
for edge in G.edges:
    x = [pos[edge[0]][0], pos[edge[1]][0]]
    y = [pos[edge[0]][1], pos[edge[1]][1]]
    z = [pos[edge[0]][2], pos[edge[1]][2]]
    ax.plot(x, y, z, c='black')

for star in stars:
    ax.scatter(star[1], star[2], star[3], label=star[0])

ax.legend()
plt.show()