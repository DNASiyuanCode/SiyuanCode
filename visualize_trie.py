import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib

# ========== 自定义画布尺寸（单位：英寸）==========
FIG_WIDTH = 12      # 宽度
FIG_HEIGHT = 12     # 高度
# ================================================

# ------------------------------
# 1. 生成示例图（替换为你的实际图）
# ------------------------------
n_nodes = 200
edge_prob = 0.03
seed = 42
G = nx.gnp_random_graph(n_nodes, edge_prob, directed=True, seed=seed)
print(G)
G.remove_nodes_from(list(nx.isolates(G)))

out_degrees = dict(G.out_degree())
in_degrees = dict(G.in_degree())
max_out = max(out_degrees.values()) if out_degrees else 1
node_colors = [plt.cm.plasma(out_degrees[n] / max_out) for n in G.nodes()]
node_sizes = [2 + 8 * (in_degrees[n] + out_degrees[n]) / (2 * max_out) for n in G.nodes()]

# ------------------------------
# 2. 布局（优先 sfdp，备选 spring）
# ------------------------------
use_graphviz = True
try:
    pos = nx.nx_agraph.graphviz_layout(G, prog='sfdp', args='-Gsize=10!')
except Exception:
    try:
        pos = nx.nx_agraph.graphviz_layout(G, prog='neato')
    except Exception:
        use_graphviz = False

if not use_graphviz:
    print("Graphviz not fully available, using spring layout.")
    pos = nx.spring_layout(G, k=0.5, iterations=100, seed=seed)

# ------------------------------
# 3. 绘图（使用自定义尺寸）
# ------------------------------
fig, ax = plt.subplots(figsize=(FIG_WIDTH, FIG_HEIGHT), facecolor='black')
ax.set_facecolor('black')

edges = list(G.edges())
edge_alphas = np.random.uniform(0.05, 0.1, size=len(edges))


for (u, v), alpha in zip(edges, edge_alphas):
    arrow = matplotlib.patches.FancyArrowPatch(
        posA=pos[u],
        posB=pos[v],
        connectionstyle="arc3,rad=0.5",   # 0.15 弧度，可调
        color='white',
        linewidth=0.15,
        alpha=alpha,
        arrowstyle='-'                      # 无箭头，纯曲线
    )
    ax.add_patch(arrow)
# for (u, v), alpha in zip(edges, edge_alphas):
#     ax.plot(
#         [pos[u][0], pos[v][0]],
#         [pos[u][1], pos[v][1]],
#         color='white',
#         linewidth=1,
#         alpha=alpha,
#         solid_capstyle='round'
#     )

nx.draw_networkx_nodes(
    G, pos,
    node_color=node_colors,
    node_size=node_sizes,
    edgecolors='white',
    linewidths=0.1,
    alpha=0.9,
    ax=ax
)

ax.set_axis_off()
plt.tight_layout(pad=0)
plt.savefig('automaton_nature_cover.png', dpi=600, bbox_inches='tight', facecolor='black')
# plt.show()