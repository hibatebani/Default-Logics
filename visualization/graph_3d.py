import random

import networkx as nx
import plotly.graph_objects as go  # type: ignore[import-untyped]


def build_figure(theories, highlighted=(), selected=None):
    """Un nœud = une théorie sauvegardée. Les liens sont aléatoires et purement décoratifs."""
    G = nx.Graph()
    ids = [t["id"] for t in theories]
    G.add_nodes_from(ids)
    rng = random.Random(42)
    for a in ids:
        for b in rng.sample(ids, min(2, len(ids))):
            if a != b:
                G.add_edge(a, b)
    pos = nx.spring_layout(G, dim=3, seed=42) if len(ids) > 1 else {i: (0, 0, 0) for i in ids}
    ex, ey, ez = [], [], []
    for a, b in G.edges:
        for c, v in zip((ex, ey, ez), range(3)):
            c += [pos[a][v], pos[b][v], None]
    edges = go.Scatter3d(
        x=ex,
        y=ey,
        z=ez,
        mode="lines",
        hoverinfo="none",
        line=dict(color="rgba(212,175,55,0.55)", width=2),
        #line=dict(color="rgba(100,180,255,0.45)", width=2),
        #line=dict(color="rgba(200,200,120,0.6)", width=2),
    )
    #colors = [
    #    "red" if i == selected else "limegreen" if i in highlighted else "#d4e157"
    #    for i in ids
    #]
    colors = [
    "#FF4D9D" if i == selected
    else "#00E6A8" if i in highlighted
    else "#D4AF37"
    for i in ids
]
    nodes = go.Scatter3d(
        x=[pos[i][0] for i in ids],
        y=[pos[i][1] for i in ids],
        z=[pos[i][2] for i in ids],
        mode="markers",
        #marker=dict(size=9, color=colors),
        marker=dict(
          size=10,
          color=colors,
          line=dict(color="rgba(255,255,255,0.7)", width=1)
        ),
        text=[f"Sauvegarde n° {i}" for i in ids],
        hoverinfo="text",
    )
    fig = go.Figure([edges, nodes])
    fig.update_layout(
        showlegend=False,
        height=560,
        margin=dict(l=0, r=0, t=0, b=0),
        scene=dict(
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            zaxis=dict(visible=False),
        ),
        paper_bgcolor="rgba(0,0,0,0)",
    )
    return fig