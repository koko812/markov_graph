import networkx as nx
import matplotlib.pyplot as plt

G = nx.DiGraph()

# 遷移確率
edges = [
    ("A","A",1.0),("A","B",0.2),
    ("B","C",0.3),("B","D",0.5),
    ("C","B",0.1),("C","C",0.3),("C","D",0.6),
    ("D","E",0.6),
    ("E","E",0.7),("E","F",0.3),
    ("F","E",0.9),("F","F",0.1)
]

for u,v,w in edges:
    G.add_edge(u,v,weight=w)

pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, node_size=2000, node_color="lightblue")
labels = { (u,v): f"{d['weight']}" for u,v,d in G.edges(data=True) }
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.show()

