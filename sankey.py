# Pipeline Sankey (All Considered → Outcomes)
# Version: Decided Against = Gray
# Built with Plotly Sankey Diagram API
# https://plotly.com/python/sankey-diagram/

import re
from collections import defaultdict, OrderedDict
import plotly.graph_objects as go

# -----------------------------
# Raw data input
# -----------------------------
raw = """
All Considered [27] No Intro
All Considered [34] Warm Intro Identified
Warm Intro Identified [3] No Response
Warm Intro Identified [31] Intro Made
Intro Made [7] No Response
Intro Made [24] Engaged
Engaged [4] Rejection
Engaged [7] Decided Against
Engaged [11] Interviews
Engaged [2] IP Side-deal
Interviews [8] Offer
Interviews [3] Rejection
""".strip()

# -----------------------------
# Parse "Origin [#] Target" lines
# -----------------------------
pattern = re.compile(r'^(.*?)\s*\[(\d+)\]\s*(.*?)$')
edges = []
for line in raw.splitlines():
    m = pattern.match(line.strip())
    if m:
        src, val, tgt = m.group(1).strip(), int(m.group(2)), m.group(3).strip()
        edges.append((src, tgt, val))

# -----------------------------
# Compute inflows / outflows
# -----------------------------
outflows = defaultdict(int)
inflows = defaultdict(int)
for s, t, v in edges:
    outflows[s] += v
    inflows[t] += v

node_totals = {}
all_nodes = set([s for s, _, _ in edges] + [t for _, t, _ in edges])
for n in all_nodes:
    node_totals[n] = inflows[n] if inflows[n] > 0 else outflows[n]

# -----------------------------
# Node layout (x, y positions)
# -----------------------------
# Adjusted so Engaged's outputs appear top-to-bottom in this order:
# Decided Against, Rejection, Interviews, Sidecar IP Deal
positions = OrderedDict([
    ('All Considered',      (0.00, 0.50)),
    ('No Intro',            (0.20, 0.15)),
    ('Warm Intro Identified',(0.20, 0.70)),
    ('Intro Made',          (0.40, 0.70)),
    ('Engaged',             (0.60, 0.60)),
    ('Interviews',          (0.80, 0.55)),
    ('Offer',               (1.00, 0.75)),
    ('Decided Against',     (0.80, 0.80)),
    ('Rejection',           (1.00, 0.45)),
    ('IP Side-deal',        (0.80, 0.40)),
    ('No Response',         (1.00, 0.10)),
])

# -----------------------------
# Build Plotly Sankey inputs
# -----------------------------
labels = [f"{name} ({node_totals.get(name,0)})" for name in positions.keys()]
label_to_idx = {l.split(' (')[0]: i for i, l in enumerate(labels)}

sources = [label_to_idx[s] for s, t, v in edges]
targets = [label_to_idx[t] for s, t, v in edges]
values  = [v for s, t, v in edges]
link_labels = [f"{s} → {t}" for s, t, v in edges]

source_totals = defaultdict(int)
for s, t, v in edges:
    source_totals[s] += v
overall_total = sum(v for s, t, v in edges if s == 'All Considered')

customdata = []
for (s, t, v) in edges:
    stage_share = v / source_totals[s] if source_totals[s] else 0
    overall_share = v / overall_total if overall_total else 0
    customdata.append([stage_share, overall_share])

# -----------------------------
# Node and Link Colors
# -----------------------------
node_colors = []
for label in labels:
    node_name = label.split(' (')[0]
    if node_name == "Offer":
        node_colors.append("rgba(0,200,0,0.8)")   # Green
    elif node_name in ["Rejection", "No Intro", "No Response"]:
        node_colors.append("rgba(200,0,0,0.8)")   # Red
    elif node_name == "Decided Against":
        node_colors.append("rgba(160,160,160,0.8)")  # Gray
    else:
        node_colors.append("rgba(0,180,0,0.5)")   # Light green for positive progress

link_colors = []
for (s, t, v) in edges:
    if t in ["Offer", "IP Side-deal", "Engaged", "Warm Intro Identified", "Intro Made", "Interviews"]:
        link_colors.append("rgba(0,200,0,0.4)")   # Green links for progress
    elif t in ["Rejection", "No Intro", "No Response"]:
        link_colors.append("rgba(200,0,0,0.4)")   # Red for losses
    elif t == "Decided Against":
        link_colors.append("rgba(160,160,160,0.4)")  # Gray for neutral exit
    else:
        link_colors.append("rgba(150,150,150,0.3)")

# -----------------------------
# Build the Sankey Figure
# -----------------------------
fig = go.Figure(data=[go.Sankey(
    arrangement="snap",
    node=dict(
        pad=20,
        thickness=20,
        label=labels,
        color=node_colors,
        x=[positions[l.split(' (')[0]][0] for l in labels],
        y=[positions[l.split(' (')[0]][1] for l in labels],
    ),
    link=dict(
        source=sources,
        target=targets,
        value=values,
        label=link_labels,
        color=link_colors,
        customdata=customdata,
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Count: %{value}<br>"
            "Share of source: %{customdata[0]:.1%}<br>"
            "Share of All Considered: %{customdata[1]:.1%}"
            "<extra></extra>"
        ),
    )
)])

fig.update_layout(
    title_text="Pipeline Sankey (All Considered → Outcomes, Decided Against = Gray)",
    font_size=12,
    width=1100,
    height=600,
)

# -----------------------------
# Export
# -----------------------------
fig.write_html("pipeline_sankey_gray_decided_against.html", include_plotlyjs=True, full_html=True)
print("Saved as pipeline_sankey_gray_decided_against.html")