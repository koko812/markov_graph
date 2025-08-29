import networkx as nx
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# グラフを作る
G = nx.cycle_graph(6)  # 6ノードの輪

# 3D用のレイアウト（spring_layoutにdim=3を指定できる）
pos = nx.spring_layout(G, dim=3, seed=42)

# 描画
fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

# ノード座標を展開
xs, ys, zs = [], [], []
for node, (x, y, z) in pos.items():
    xs.append(x); ys.append(y); zs.append(z)
    ax.text(x, y, z, str(node))  # ノードラベル

# ノード
ax.scatter(xs, ys, zs, s=100, c="skyblue")

# エッジ
for u, v in G.edges():
    x = [pos[u][0], pos[v][0]]
    y = [pos[u][1], pos[v][1]]
    z = [pos[u][2], pos[v][2]]
    ax.plot(x, y, z, c="gray")

plt.show()

