from graphviz import Digraph

dot = Digraph()

# 状態
states = ["A","B","C","D","E","F"]
for s in states:
    dot.node(s)

# 遷移（確率付きラベル）
dot.edge("A", "A", label="1.0")
dot.edge("A", "B", label="0.2")
dot.edge("B", "C", label="0.3")
dot.edge("B", "D", label="0.5")
dot.edge("C", "B", label="0.1")
dot.edge("C", "C", label="0.3")
dot.edge("C", "D", label="0.6")
dot.edge("D", "E", label="0.6")
dot.edge("E", "E", label="0.7")
dot.edge("E", "F", label="0.3")
dot.edge("F", "E", label="0.9")
dot.edge("F", "F", label="0.1")

dot.render("markov_chain", format="png", cleanup=True)

