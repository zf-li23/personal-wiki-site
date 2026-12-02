"""Ring, 2D mesh, 2D torus, 4-cube and a two-level fat tree (leaf-spine)."""
import wikigraph as G

fig, axes = G.panels(5, 3.2, 3.2, titles=["ring (8)", "2D mesh (4x4)", "2D torus (4x4)",
                                          "hypercube (4-cube)", "fat tree / leaf-spine"])

# ring
pos = G.circle(range(8), radius=1.45, center=(1.6, 1.6))
G.draw(axes[0], pos, [(i, (i + 1) % 8) for i in range(8)], labels=False)

# mesh and torus
mesh = {(r, c): (c * 1.05 + 0.03, r * 1.05 + 0.03) for r in range(4) for c in range(4)}
edges = [((r, c), (r, c + 1)) for r in range(4) for c in range(3)] + \
        [((r, c), (r + 1, c)) for r in range(3) for c in range(4)]
G.draw(axes[1], mesh, edges, labels=False)
G.draw(axes[2], mesh, edges, labels=False)
for k in range(4):
    a, b = mesh[(k, 0)], mesh[(k, 3)]
    G.curve(axes[2], [a, (a[0] + 0.6, a[1] + 0.35), (b[0] - 0.6, b[1] + 0.35), b], colour=G.BLUE, width=1.0)
    a, b = mesh[(0, k)], mesh[(3, k)]
    G.curve(axes[2], [a, (a[0] + 0.35, a[1] + 0.6), (b[0] + 0.35, b[1] - 0.6), b], colour=G.BLUE, width=1.0)

# 4-cube: two 3-cubes side by side, corresponding corners joined
cube = {}
for v in range(16):
    b0, b1, b2, b3 = v & 1, (v >> 1) & 1, (v >> 2) & 1, (v >> 3) & 1
    cube[v] = (b0 * 0.9 + b1 * 0.4 + b3 * 1.9, b2 * 1.2 + b1 * 0.45 + b3 * 0.8 + 0.3)
cedges = [(u, u ^ (1 << d)) for u in range(16) for d in range(4) if u < u ^ (1 << d)]
G.draw(axes[3], cube, cedges, labels=False, radius=0.12,
       highlight={(u, u ^ 8): G.BLUE for u in range(8)})

# leaf-spine: 2 spines, 4 leaves, 8 hosts
ft = {f"s{i}": (0.8 + 1.6 * i, 3.0) for i in range(2)}
ft.update({f"l{i}": (0.2 + 0.93 * i, 1.7) for i in range(4)})
ft.update({f"h{i}": (-0.05 + 0.465 * i, 0.3) for i in range(8)})
fedges = [(f"s{i}", f"l{j}") for i in range(2) for j in range(4)] + [(f"l{j}", f"h{h}") for j in range(4) for h in (2 * j, 2 * j + 1)]
G.draw(axes[4], ft, fedges, labels=False, radius=0.14,
       vertex_color={**{f"s{i}": G.AMBER for i in range(2)}, **{f"l{i}": G.GREEN for i in range(4)}})
axes[4].text(3.35, 3.0, "spine", fontsize=8, va="center")
axes[4].text(3.35, 1.7, "leaf", fontsize=8, va="center")
axes[4].text(3.35, 0.3, "hosts", fontsize=8, va="center")
