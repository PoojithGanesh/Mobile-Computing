import networkx as nx
import matplotlib.pyplot as plt
G = nx.Graph()
G.add_edges_from([
    ("A", "B"), ("A", "C"),
    ("B", "D"), ("C", "D"),
    ("D", "E"), ("E", "F")
])
print("Nodes:", G.nodes())
print("Connections:", G.edges())
print("Network connected:", nx.is_connected(G))
print("Shortest path:", nx.shortest_path(G, "A", "F"))
nx.draw(G, with_labels=True, node_size=1000)
plt.title("Ad Hoc Network Simulation")
plt.show()
