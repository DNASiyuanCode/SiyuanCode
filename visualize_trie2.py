import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
import numpy as np
import json

with open("visualize.json", "r") as f_vis:
    vis = json.load(f_vis)
edges = []
edges.extend([(i, j, 'tree') for i, j, color in vis[1]])
edges.extend([(i, j, 'press'+str(color)) for i, j, color in vis[2]])
# print(edges)


G = nx.DiGraph()
for u, v, etype in edges:
    G.add_edge(u, v, type=etype)


tree_edges = [(i, j) for i, j, color in vis[1]]
press_edge = [(i, j) for i, j, color in vis[2]]

print("========== 2. 布局：使用 dot 保持树层次 ==========")
print("Graphviz not available, using hierarchical spring layout.")
pos = nx.spring_layout(G, k=0.5, iterations=100, seed=42)
# try:
#     pos = nx.nx_agraph.graphviz_layout(G, prog='dot', args='-Grankdir=TB')
# except Exception:
#     # 如果 graphviz 不可用，回退到分层弹簧布局（效果较差）
#     print("Graphviz not available, using hierarchical spring layout.")
#     pos = nx.spring_layout(G, k=0.5, iterations=100, seed=42)

print("# ========== 3. 绘图 ==========")
FIG_WIDTH, FIG_HEIGHT = 12, 6.75
fig, ax = plt.subplots(figsize=(FIG_WIDTH, FIG_HEIGHT), facecolor='black')
ax.set_facecolor('black')

# --- 节点属性：按深度着色 ---
# 计算节点深度（从根节点0开始）
depth = {}
queue = [0]
depth[0] = 0
visited = {0}
while queue:
    current = queue.pop(0)
    for neighbor in G.successors(current):
        if neighbor not in visited:
            # print(neighbor, G[current][neighbor].get('type'))
            # if neighbor not in visited and G[current][neighbor].get('type') == 'tree':
            depth[neighbor] = depth[current] + 1
            visited.add(neighbor)
            queue.append(neighbor)
for node in G.nodes():
    if node not in depth:
        depth[node] = 0
# print(depth)
max_depth = max(depth.values()) if depth else 1
node_colors = [plt.cm.plasma(depth[n] / max_depth) for n in G.nodes()]
node_sizes = [10 + 90 * depth[n] / max_depth for n in G.nodes()]  # 越深越大

print("--- 绘制树边（白色，较粗，较亮）---")
for u, v in tree_edges:
    arrow = FancyArrowPatch(
        posA=pos[u], posB=pos[v],
        connectionstyle="arc3,rad=0.1",
        color='white',
        linewidth=1,
        alpha=0.15,
        arrowstyle='-'
    )
    ax.add_patch(arrow)

# --- 绘制 press 边（橙色，细，半透明虚线）---
for u, v, color in vis[2]:
    # 为避免与树边混淆，使用虚线并降低透明度
    arrow = FancyArrowPatch(
        posA=pos[u], posB=pos[v],
        connectionstyle="arc3,rad=0.25",   # 更大的弧度以区分
        color=plt.cm.rainbow(color / 3.0),
        linewidth=1,
        alpha=0.15,
        # linestyle='dashed',
        arrowstyle='-'
    )
    ax.add_patch(arrow)

# --- 绘制节点 ---
nx.draw_networkx_nodes(
    G, pos,
    node_color=node_colors,
    node_size=node_sizes,
    edgecolors='white',
    linewidths=0.5,
    alpha=0.5,
    ax=ax
)

# 可选：标记终止节点（模式串结尾）加外圈
# 假设节点7是终止状态
# terminal_nodes = [7]
# nx.draw_networkx_nodes(
#     G, pos,
#     nodelist=terminal_nodes,
#     node_color='none',
#     node_size=1.5,  # 简化，实际需对应
#     edgecolors='lime',
#     linewidths=2,
#     ax=ax
# )

ax.set_axis_off()
plt.tight_layout(pad=0)
plt.savefig('trie_automaton_nature_view_HD.jpg', dpi=1200, bbox_inches='tight', facecolor='black')
# plt.show()