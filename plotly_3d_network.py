import networkx as nx
import plotly.graph_objects as go

G = nx.barabasi_albert_graph(20, 2)
pos = nx.spring_layout(G, dim=3, seed=42)

# ノードの座標
Xn, Yn, Zn = [], [], []
for k, (x, y, z) in pos.items():
    Xn.append(x); Yn.append(y); Zn.append(z)

# エッジの座標
Xe, Ye, Ze = [], [], []
for u, v in G.edges():
    Xe += [pos[u][0], pos[v][0], None]
    Ye += [pos[u][1], pos[v][1], None]
    Ze += [pos[u][2], pos[v][2], None]

edge_trace = go.Scatter3d(
    x=Xe, y=Ye, z=Ze,
    mode="lines",
    line=dict(color="gray", width=2)
)

node_trace = go.Scatter3d(
    x=Xn, y=Yn, z=Zn,
    mode="markers+text",
    text=[str(i) for i in G.nodes()],
    textposition="top center",
    marker=dict(size=6, color="skyblue")
)

fig = go.Figure(data=[edge_trace, node_trace])
fig.show()

