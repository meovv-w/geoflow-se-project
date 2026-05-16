# GeoFlow Final Report Figures v2 - Professional redesign
# Run: python3 geoflow_figures_v2.py

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch
import numpy as np

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'figure.dpi': 200})

COLORS = {
    'B': '#1565C0', 'G': '#2E7D32', 'O': '#E65100',
    'P': '#6A1B9A', 'R': '#C62828', 'N': '#37474F',
    'L': '#ECEFF1', 'W': '#FFFFFF',
}

def rbox(ax, x, y, w, h, color, alpha=0.12, lw=2):
    b = FancyBboxPatch((x,y), w, h, boxstyle='round,pad=0.06', facecolor=color, alpha=alpha, edgecolor=color, linewidth=lw)
    ax.add_patch(b)
    return b

def white_box(ax, x, y, w, h, color, lw=1.2):
    b = FancyBboxPatch((x,y), w, h, boxstyle='round,pad=0.04', facecolor='white', edgecolor=color, linewidth=lw)
    ax.add_patch(b)
    return b

def arrow(ax, x1, y1, x2, y2, color='#78909C', lw=2):
    ax.annotate('', xy=(x2,y2), xytext=(x1,y1),
                arrowprops=dict(arrowstyle='->', color=color, lw=lw, connectionstyle='arc3,rad=0'))

def ccirc(ax, x, y, n, color):
    c = Circle((x,y), 0.16, facecolor=color, edgecolor='white', linewidth=2, zorder=5)
    ax.add_patch(c)
    ax.text(x, y, str(n), ha='center', va='center', fontsize=6.5, fontweight='bold', color='white', zorder=6)

# ══════════════════════════════════════════════════════════════════════════════════
# FIGURE 1: Overall System Architecture
# ══════════════════════════════════════════════════════════════════════════════════

fig, ax = plt.subplots(1,1,figsize=(14,8))
ax.set_xlim(0,14); ax.set_ylim(0,8); ax.axis('off')

ax.text(7, 7.7, 'GeoFlow System Architecture', ha='center', fontsize=16, fontweight='bold', color=COLORS['N'])
ax.text(7, 7.3, 'Three-layer architecture running in a single Python process, deployed via Docker',
        ha='center', fontsize=10, color='#78909C')

# Outer Docker boundary
rbox(ax, 0.15, 0.15, 13.7, 7.1, COLORS['N'], lw=2, alpha=0.03)
ax.text(7.0, 7.15, 'Docker Container  (python:3.11-slim + libgl1/libglib2.0-0)',
        ha='center', fontsize=9, fontweight='bold', color=COLORS['N'])

# ------- Layer 1: Presentation -------
y1, h1 = 5.0, 1.9
rbox(ax, 1.5, y1, 11.0, h1, COLORS['B'], lw=2.5, alpha=0.10)
ax.text(7.0, y1+h1-0.3, 'PRESENTATION LAYER', ha='center', fontsize=12, fontweight='bold', color=COLORS['B'])
ax.text(7.0, y1+h1-0.75, 'Streamlit Web UI -- app_intersection.py (~340 lines)',
        ha='center', fontsize=9, color='#455A64')
ax.text(7.0, y1+h1-1.1, 'Port 8501  |  Streamlit 1.x  |  st.cache_resource for analyzer state',
        ha='center', fontsize=8, color='#78909C')

# 3 UI feature boxes
ui_items = [
    (2.7, 'Image Upload', 'Single & Batch modes\nDrag-and-drop + file picker\nPNG/JPG/JPEG/BMP validation'),
    (7.0, 'Parameter Control', '5 interactive sliders\nCanny low/high, Hough threshold\nmin line length, max gap'),
    (11.3, 'Results Display', 'Original + debug overlay\n3 score cards with progress bars\nGBK CSV export button'),
]
for x, title, desc in ui_items:
    white_box(ax, x-1.5, y1+0.2, 2.8, 1.1, COLORS['B'], lw=1.0)
    ax.text(x, y1+1.0, title, ha='center', fontsize=8.5, fontweight='bold', color=COLORS['B'])
    ax.text(x, y1+0.45, desc, ha='center', fontsize=6.5, color='#546E7A')

# ------- Layer 2: Processing -------
y2, h2 = 2.5, 2.2
rbox(ax, 1.5, y2, 11.0, h2, COLORS['G'], lw=2.5, alpha=0.10)
ax.text(7.0, y2+h2-0.2, 'PROCESSING LAYER', ha='center', fontsize=12, fontweight='bold', color=COLORS['G'])
ax.text(7.0, y2+h2-0.65, 'IntersectionAnalyzer Class  --  intersection_analyzer.py (~390 lines)',
        ha='center', fontsize=9, color='#455A64')

# Pipeline: 7 steps
steps = [
    (2.2, 'BGR to\nGrayscale', 'cv2.cvtColor()'),
    (4.0, 'Canny\nEdges', 'low=50\nhigh=150'),
    (5.8, 'HoughLinesP\nLines', 'thresh=50\nminLen=40'),
    (7.6, 'Intersection\nCounting', 'pairwise lines\n10px dedup'),
    (9.4, 'HoughCircles\nRoundabout', 'param2=15\n+8 bonus'),
    (11.2, 'Score\nLookup', 'table [0,100]\nadjustments'),
]
for i, (x, title, desc) in enumerate(steps):
    white_box(ax, x-0.85, y2+0.35, 1.75, 1.1, COLORS['G'], lw=1.2)
    ax.text(x, y2+1.1, title, ha='center', fontsize=7.5, fontweight='bold', color=COLORS['G'])
    ax.text(x, y2+0.55, desc, ha='center', fontsize=6.5, color='#546E7A')
    if i < len(steps)-1:
        arrow(ax, x+0.93, y2+0.95, x+0.98, y2+0.95, COLORS['G'], lw=1.5)

# ------- Layer 3: Data -------
y3, h3 = 0.35, 1.9
rbox(ax, 1.5, y3, 11.0, h3, COLORS['O'], lw=2.5, alpha=0.10)
ax.text(7.0, y3+h3-0.2, 'DATA & OUTPUT LAYER', ha='center', fontsize=12, fontweight='bold', color=COLORS['O'])

# Input side
white_box(ax, 2.3, y3+0.3, 3.0, 0.9, COLORS['O'], lw=1.0)
ax.text(3.8, y3+0.85, 'Input', ha='center', fontsize=8, fontweight='bold', color=COLORS['O'])
ax.text(3.8, y3+0.45, 'cv2.imread() / imdecode()\nGoogle Maps screenshots', ha='center', fontsize=7, color='#546E7A')

# Output fields
fields = ['safety_score\n0-100', 'risk_level\nsafe/moderate/etc', 'intersection_count\ninteger', 'num_roads\n1-6+', 'is_roundabout\nbool', 'is_irregular\nbool']
for i, f in enumerate(fields):
    x = 6.5 + i*1.35
    white_box(ax, x, y3+0.3, 1.2, 0.9, COLORS['O'], lw=1.0)
    ax.text(x+0.6, y3+0.85, f.split('\n')[0], ha='center', fontsize=6.5, fontweight='bold', color=COLORS['O'])
    ax.text(x+0.6, y3+0.5, f.split('\n')[1], ha='center', fontsize=6, color='#546E7A')

# Layer arrows
arrow(ax, 7.0, y1-0.05, 7.0, y2+h2+0.05, '#90A4AE', lw=2)
arrow(ax, 7.0, y2-0.05, 7.0, y3+h3+0.05, '#90A4AE', lw=2)

plt.tight_layout(pad=0.5)
plt.savefig('fig1_architecture.png', dpi=200, bbox_inches='tight', facecolor='white')
plt.close()
print('OK: fig1_architecture.png')

# ══════════════════════════════════════════════════════════════════════════════════
# FIGURE 2: Component Interaction / Data Flow
# ══════════════════════════════════════════════════════════════════════════════════

fig, ax = plt.subplots(1,1,figsize=(14,8))
ax.set_xlim(0,14); ax.set_ylim(0,8); ax.axis('off')

ax.text(7, 7.7, 'Component Interaction & Data Flow', ha='center', fontsize=14, fontweight='bold', color=COLORS['N'])
ax.text(7, 7.35, 'Synchronous single-threaded pipeline --- no network calls, no database, no concurrency',
        ha='center', fontsize=9, color='#78909C')

# 3 swimlane columns
swim = [('User Browser\n(Client)', 2.5, COLORS['B']),
        ('Streamlit\n(UI Layer)', 7.0, COLORS['G']),
        ('IntersectionAnalyzer\n(Processing Layer)', 11.5, COLORS['O'])]
for name, cx, c in swim:
    rbox(ax, cx-1.4, 6.8, 2.8, 0.55, c, lw=2, alpha=0.12)
    ax.text(cx, 7.07, name, ha='center', fontsize=8.5, fontweight='bold', color=c)
    ax.axvline(x=cx, ymin=0.05, ymax=0.83, color=c, alpha=0.2, linestyle='--', linewidth=1.5)

# Sequence steps with more detail
steps = [
    (2.5, 7.0, 'Upload screenshot\n(drag-drop/file picker)', 6.2, COLORS['B'],
     'file_uploader widget\naccepts PNG/JPG/BMP'),
    (7.0, 11.5, 'decode bytes → array\ncv2.imdecode()', 5.4, COLORS['G'],
     'numpy array\nHxWx3 uint8'),
    (11.5, 11.5, '=== EXECUTE CV PIPELINE ===\n(inside analyze_from_array)', 4.4, COLORS['O'],
     'cvtColor → Canny → HoughLinesP\n→ count_intersections (10px dedup)\n→ HoughCircles → cluster_roads\n→ calculate_score (lookup table)'),
    (11.5, 7.0, 'return IntersectionFeatures\ndataclass', 2.8, COLORS['O'],
     '10 fields: safety_score,\nline_count, intersection_count,\nnum_roads, is_roundabout...'),
    (7.0, 2.5, 'render results:\nimage + overlay + cards', 1.6, COLORS['B'],
     'Two-column layout\nscore cards + risk badge\nCSV download button'),
]

for fx, tx, label, y, c, detail in steps:
    if fx != tx:
        arrow(ax, fx, y, tx, y, c, lw=2.5)
        lx = (fx+tx)/2
        ax.text(lx, y+0.2, label, ha='center', fontsize=8, fontweight='bold', color=c,
                bbox=dict(facecolor='white', edgecolor='none', alpha=0.85, pad=2))
    else:
        # self loop
        white_box(ax, fx-1.8, y-0.5, 3.6, 1.0, c, lw=1.5)
        ax.text(fx, y, label, ha='center', fontsize=7.5, fontweight='bold', color=c)
    
    if detail:
        dx = fx if fx == tx else tx
        ax.text(dx, y-0.5, detail, ha='center', fontsize=6.5, color='#546E7A',
                bbox=dict(facecolor='white', edgecolor='#CFD8DC', alpha=0.85, pad=2,
                         boxstyle='round,pad=0.2'))

# Output summary bar
rbox(ax, 0.8, 0.15, 12.4, 0.55, '#37474F', alpha=0.06, lw=2)
ax.text(7, 0.42, 'Output: IntersectionFeatures{ safety_score, risk_level, line_count, intersection_count, num_roads, is_roundabout, is_irregular, road_angles }',
        ha='center', fontsize=8, fontweight='bold', color='#37474F', family='monospace')

plt.tight_layout(pad=0.5)
plt.savefig('fig2_dataflow.png', dpi=200, bbox_inches='tight', facecolor='white')
plt.close()
print('OK: fig2_dataflow.png')

# ══════════════════════════════════════════════════════════════════════════════════
# FIGURE 3: Normal Workflow
# ══════════════════════════════════════════════════════════════════════════════════

fig, ax = plt.subplots(1,1,figsize=(14,8))
ax.set_xlim(0,14); ax.set_ylim(0,8); ax.axis('off')

ax.text(7, 7.7, 'Normal System Workflow', ha='center', fontsize=15, fontweight='bold', color=COLORS['N'])
ax.text(7, 7.35, 'Single Image Mode (Batch mode follows same steps with multi-file upload and CSV export)',
        ha='center', fontsize=9, color='#78909C')

# Swimlane divider
ax.axhline(y=4.5, xmin=0.03, xmax=0.97, color='#B0BEC5', linewidth=2, linestyle='--')
ax.text(0.3, 6.5, 'USER', fontsize=12, fontweight='bold', color=COLORS['B'], rotation=90, va='center')
ax.text(0.3, 3.5, 'SYSTEM', fontsize=12, fontweight='bold', color=COLORS['G'], rotation=90, va='center')
# Vertical divider between user and system
ax.axhline(y=4.5, xmin=0.03, xmax=0.97, color='#B0BEC5', linewidth=2)

# 4 steps
steps = [
    (1, 'Upload\nScreenshot', COLORS['B'],
     'Navigate to localhost:8501\nSelect "Single Image" mode\nDrag-and-drop or file picker\nSupports PNG/JPG/JPEG/BMP',
     'file_uploader validates format\ncv2.imdecode() → numpy array\nPass to cached IntersectionAnalyzer',
     COLORS['G']),
    (2, 'Configure\nParameters', COLORS['B'],
     '(Optional) Adjust 5 CV sliders:\nCanny low/high · Hough threshold\nMin line length · Max gap\nReal-time visual feedback',
     'Cache invalidation triggers\nre-analysis on each slider change\nResults update instantly',
     COLORS['G']),
    (3, 'Review\nResults', COLORS['B'],
     'Two-column layout:\nOriginal image (left)\nDebug overlay (right)\nScore cards + risk badge below',
     'Green = detected road lines\nRed = intersection points\nBlue = roundabout circles\n3 gradient score cards',
     COLORS['G']),
    (4, 'Export\nData', COLORS['B'],
     '(Batch mode only)\nClick "Download CSV"\nGBK-encoded for Chinese Excel\nSummary statistics shown',
     'CSV with per-image metrics:\nsafety_score, intersections,\nline_count, risk_level\nAverage/ total stats',
     COLORS['G']),
]

for i, (n, title, uc, ut, st, sc) in enumerate(steps):
    x = 1.0 + i*3.2
    
    # Step circle on divider
    ccirc(ax, x+1.45, 4.5, n, uc if i%2==0 else sc)
    
    # User lane
    rbox(ax, x, 5.0, 2.9, 2.3, uc, lw=2, alpha=0.08)
    ax.text(x+1.45, 7.0, title, ha='center', fontsize=9, fontweight='bold', color=uc)
    ax.text(x+1.45, 5.8, ut, ha='center', fontsize=7.5, color='#455A64')
    
    # System lane
    rbox(ax, x, 0.2, 2.9, 4.0, sc, lw=1.5, alpha=0.06)
    ax.text(x+1.45, 3.8, st, ha='center', fontsize=7.2, color='#455A64')
    
    # Vertical arrow between user and system
    mid_x = x+1.45
    ax.annotate('', xy=(mid_x, 5.0), xytext=(mid_x, 4.7),
                arrowprops=dict(arrowstyle='->', color='#90A4AE', lw=1.5))
    ax.annotate('', xy=(mid_x, 4.3), xytext=(mid_x, 4.0),
                arrowprops=dict(arrowstyle='->', color='#90A4AE', lw=1.5))
    
    # Horizontal arrow between steps
    if i < 3:
        arrow(ax, x+3.0, 6.15, x+3.15, 6.15, '#B0BEC5', lw=2.5)

# Footer
rbox(ax, 1.0, 0.05, 12, 0.12, '#78909C', lw=0, alpha=0)
ax.text(7, 0.11, 'Analysis: < 3 seconds on CPU  |  Zero training data  |  Deterministic  |  No GPU  |  Fully offline',
        ha='center', fontsize=8, color='#546E7A', fontweight='bold')

plt.tight_layout(pad=0.5)
plt.savefig('fig3_workflow.png', dpi=200, bbox_inches='tight', facecolor='white')
plt.close()
print('OK: fig3_workflow.png')

# ══════════════════════════════════════════════════════════════════════════════════
# FIGURE 4: Scoring Algorithm Pipeline (COMPLETELY REDONE - cleaner, denser)
# ══════════════════════════════════════════════════════════════════════════════════

fig, ax = plt.subplots(1,1,figsize=(14,9))
ax.set_xlim(0,14); ax.set_ylim(0,9); ax.axis('off')

ax.text(7, 8.7, 'Safety Scoring Algorithm', ha='center', fontsize=15, fontweight='bold', color=COLORS['N'])
ax.text(7, 8.35, 'Deterministic rule-based scoring pipeline --- no training, no model weights, no GPU',
        ha='center', fontsize=9, color='#78909C')

# ----- Row 1: Processing Pipeline (horizontal) -----
steps = [
    ('Input\nImage', COLORS['N']),
    ('Grayscale\nConversion', '#455A64'),
    ('Canny\nEdge Detection', COLORS['B']),
    ('HoughLinesP\nLine Detection', COLORS['G']),
    ('Intersection\nCounting (10px)', COLORS['O']),
    ('Roundabout\nDetection (Circles)', COLORS['P']),
    ('Road Angle\nClustering (20deg)', COLORS['R']),
    ('Scoring\nLookup Table', '#37474F'),
]

sx, sw = 0.5, 1.65
for i, (title, c) in enumerate(steps):
    x = sx + i*sw
    rbox(ax, x, 6.8, 1.45, 1.4, c, lw=2.5, alpha=0.12)
    ax.text(x+0.72, 7.5, title, ha='center', fontsize=8.5, fontweight='bold', color=c)
    ccirc(ax, x+0.12, 8.0, i+1, c)
    if i < len(steps)-1:
        arrow(ax, x+1.48, 7.5, x+1.57, 7.5, c, lw=2)

# ----- Middle Row: Lookup Table + Adjustments side by side -----

# LEFT: Sliding scale
ty = 4.0; th = 2.3
rbox(ax, 0.5, ty, 6.8, th, COLORS['O'], lw=2, alpha=0.06)
ax.text(3.9, ty+th-0.15, 'Scoring Lookup Table  (Primary Metric: Intersection Count)',
        ha='center', fontsize=9.5, fontweight='bold', color=COLORS['O'])

# Visual: sliding scale with thresholds
scale_y = ty + 1.2
ax.annotate('', xy=(1.0, scale_y), xytext=(7.0, scale_y),
            arrowprops=dict(arrowstyle='<->', color=COLORS['O'], lw=3))
# Markers
vals = [('0', 1.0), ('1', 1.85), ('2', 2.7), ('3', 3.55), ('4', 4.4), ('5-6', 5.25), ('7-8', 6.1), ('>8', 6.95)]
scores = [95, 85, 80, 70, 65, 55, 45, 35]
for (v, x), sc in zip(vals, scores):
    ax.plot(x, scale_y, 'o', color=COLORS['O'], markersize=8, zorder=3)
    ax.text(x, scale_y-0.3, v, ha='center', fontsize=7, fontweight='bold', color=COLORS['O'])
    # Score label above
    ax.text(x, scale_y+0.25, f'{sc}', ha='center', fontsize=7.5, fontweight='bold', color='#333',
            bbox=dict(facecolor='white', edgecolor=COLORS['O'], alpha=0.8, pad=1, boxstyle='round,pad=0.05'))
ax.text(1.0, scale_y-0.65, 'fewer intersections  →  higher safety', ha='center', fontsize=7, color='#78909C', style='italic')
ax.text(7.0, scale_y-0.65, 'more intersections  →  lower safety', ha='center', fontsize=7, color='#78909C', style='italic')

# RIGHT: Adjustments
adj_x = 7.7
rbox(ax, adj_x, ty, 5.8, th, COLORS['P'], lw=2, alpha=0.06)
ax.text(adj_x+2.9, ty+th-0.15, 'Score Adjustments', ha='center', fontsize=9.5, fontweight='bold', color=COLORS['P'])

adj_list = [
    ('+', '8', 'Roundabout Detected', 'HoughCircles finds circular road structure', COLORS['G']),
    ('-', '10', 'Irregular Intersection', 'Angle std dev > 45deg  or  roads >= 5', COLORS['R']),
    ('-', '5', '5+ Branch Roads', 'Clustering yields >= 5 distinct road directions', COLORS['O']),
]
for i, (sign, val, title, desc, c) in enumerate(adj_list):
    y = ty + th - 0.55 - i*0.55
    # Sign circle
    sc = Circle((adj_x+0.3, y), 0.18, facecolor=c, edgecolor='white', linewidth=2, zorder=5)
    ax.add_patch(sc)
    ax.text(adj_x+0.3, y, sign+val, ha='center', va='center', fontsize=7, fontweight='bold', color='white', zorder=6)
    ax.text(adj_x+0.65, y+0.1, title, fontsize=8, fontweight='bold', color=c, va='center')
    ax.text(adj_x+0.65, y-0.15, desc, fontsize=6.5, color='#546E7A', va='top')

# Clamp box
cly = ty + 0.1
white_box(ax, adj_x+0.1, cly, 5.5, 0.45, COLORS['N'], lw=1.5)
ax.text(adj_x+2.85, cly+0.22, 'Final Clamp:  score = max(0, min(100, score))', ha='center', fontsize=8,
        fontweight='bold', color=COLORS['N'], family='monospace')

# ----- Bottom: Formula + Examples -----
by = 0.3; bh = 3.4
rbox(ax, 0.5, by, 13.0, bh, '#607D8B', lw=2, alpha=0.06)
ax.text(7, by+bh-0.2, 'Formula & Examples', ha='center', fontsize=11, fontweight='bold', color='#37474F')

# Formula box
white_box(ax, 0.8, by+2.2, 12.4, 0.8, '#37474F', lw=2)
ax.text(7, by+2.6, 'score = clamp( lookup(intersection_count) + roundabout_bonus( +8 ) - irregularity_penalty( -10 ) - many_roads_penalty( -5 if roads >= 5 ), 0, 100 )',
        ha='center', fontsize=8.5, fontweight='bold', color='#263238', family='monospace')

# Examples
examples = [
    ('Straight Highway (no intersections)',
     'intersections=0 → base=95, no adjustments → score=95',
     'Highest possible score -- simplest intersection geometry'),
    ('Standard 4-way Cross with Roundabout',
     'intersections=4 → base=65, roundabout(+8) → score=73',
     'Roundabout bonus recognizes engineered solution reduces conflict points'),
    ('Irregular 5-way Junction',
     'intersections=3 → base=70, irregular(-10), 5roads(-5) → score=55',
     'Multiple penalties compound for complex, non-standard geometry'),
]

for i, (title, formula, desc) in enumerate(examples):
    y = by + 0.25 + i*0.65
    ax.text(1.0, y+0.2, title, fontsize=8.5, fontweight='bold', color='#37474F', va='center')
    ax.text(1.0, y-0.15, formula, fontsize=7.5, color=COLORS['O'], family='monospace', va='top')
    ax.text(7.5, y, desc, fontsize=7, color='#546E7A', va='center')

plt.tight_layout(pad=0.5)
plt.savefig('fig4_scoring.png', dpi=200, bbox_inches='tight', facecolor='white')
plt.close()
print('OK: fig4_scoring.png')

print('\nAll 4 figures saved!')
