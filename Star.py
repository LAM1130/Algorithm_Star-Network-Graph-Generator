import csv
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import networkx as nx

def read_star_data(file_path):
    stars = []
    with open(file_path, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        for row in reader:
            name, x, y, z, weight, profit = row
            stars.append((name, int(x), int(y), int(z), int(weight), int(profit)))
    return stars

def read_edge_data(file_path):
    edges = []
    with open(file_path, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        for row in reader:
            star1, star2, distance = row
            edges.append((star1, star2, float(distance)))
    return edges

def draw_3d_graph(stars, edges):
    G = nx.Graph()

    # Add nodes with positions
    for star in stars:
        G.add_node(star[0], pos=(star[1], star[2], star[3]))

    # Add edges with distances
    for edge in edges:
        G.add_edge(edge[0], edge[1], distance=edge[2])

    pos = nx.get_node_attributes(G, 'pos')
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    # Draw edges
    for edge in G.edges:
        x = [pos[edge[0]][0], pos[edge[1]][0]]
        y = [pos[edge[0]][1], pos[edge[1]][1]]
        z = [pos[edge[0]][2], pos[edge[1]][2]]
        ax.plot(x, y, z, c='black')

    # Draw nodes
    for star in stars:
        ax.scatter(star[1], star[2], star[3], label=star[0])

    ax.legend()
    plt.show()

if __name__ == "__main__":
    stars = read_star_data('dataset2/stars.csv')
    edges = read_edge_data('dataset2/edges.csv')
    draw_3d_graph(stars, edges)
