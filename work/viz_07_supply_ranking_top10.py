#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.patches import Circle
import matplotlib.patches as mpatches

# Set up Korean font support
plt.rcParams['axes.unicode_minus'] = False
font_names = ['NanumGothic', 'NanumBarunGothic', 'AppleGothic', 'Malgun Gothic', 'DejaVu Sans']
for font_name in font_names:
    try:
        fm.findfont(fm.FontProperties(family=font_name))
        plt.rcParams['font.family'] = font_name
        print(f"Using font: {font_name}")
        break
    except:
        continue

# Data
data = [
    (1, "성신여대입구역 4번", "골목상권", 1.2598, 3.179, 0.771),
    (2, "외대앞역 1번", "골목상권", 1.2579, 3.198, 0.767),
    (3, "광나루역 1번", "골목상권", 1.2561, 3.136, 0.766),
    (4, "쌍문역1번(쌍리단길)", "골목상권", 1.2561, 2.818, 0.775),
    (5, "경향신문사", "골목상권", 1.2547, 2.966, 0.765),
    (6, "숭실대입구역 4번", "골목상권", 1.2520, 2.587, 0.777),
    (7, "서원동상점가", "전통시장", 1.2519, 2.890, 0.764),
    (8, "시청역 8번", "발달상권", 1.2511, 2.569, 0.778),
    (9, "홍대소상공인상점가", "전통시장", 1.2501, 3.231, 0.751),
    (10, "국기원", "골목상권", 1.2402, 2.418, 0.768),
]

df = pd.DataFrame(data, columns=['rank', 'district', 'type', 'score', 'residual', 'supply_pct'])

print("Data loaded:")
print(df)

# Define colors
type_colors = {
    '골목상권': '#4ECDC4',
    '전통시장': '#FFE66D',
    '발달상권': '#FF6B6B'
}

# Create figure with dark background
fig, ax = plt.subplots(figsize=(13, 8), facecolor='#1a1a2e', dpi=150)
ax.set_facecolor('#1a1a2e')

# Create horizontal bars
y_pos = np.arange(len(df))
colors = [type_colors[t] for t in df['type']]

bars = ax.barh(y_pos, df['score'], color=colors, alpha=0.85, height=0.7)

# Set x-axis range
ax.set_xlim(1.22, 1.27)

# Add rank badges, names, and stats
for idx, (i, row) in enumerate(zip(y_pos, df.iterrows())):
    row = row[1]

    # Rank badge on far left
    badge_x = 1.2185
    circle = Circle((badge_x, i), 0.008, color='white', zorder=10, transform=ax.get_xaxis_transform())
    ax.add_patch(circle)
    ax.text(badge_x, i, str(int(row['rank'])), ha='center', va='center',
            fontsize=9, fontweight='bold', color='#1a1a2e', zorder=11, transform=ax.get_xaxis_transform())

    # District name and stats on the left
    stats_text = f"잔차: +{row['residual']:.2f} | 공급부족: {row['supply_pct']:.2f}"
    ax.text(1.2195, i + 0.15, row['district'], ha='left', va='center',
            fontsize=10, color='white', fontweight='bold', transform=ax.get_xaxis_transform())
    ax.text(1.2195, i - 0.15, stats_text, ha='left', va='center',
            fontsize=7.5, color='#888888', transform=ax.get_xaxis_transform())

    # Score value at the right end
    ax.text(row['score'] - 0.0005, i, f"{row['score']:.4f}", ha='right', va='center',
            fontsize=9, color='white', fontweight='bold')

# Styling
ax.set_yticks(y_pos)
ax.set_yticklabels([])
ax.set_xlabel('')
ax.set_xticks([])

# White gridlines
ax.grid(axis='x', color='white', alpha=0.15, linestyle='-', linewidth=0.5)
ax.set_axisbelow(True)

# Title and subtitle
ax.text(0.5, 1.08, '블루오션 상권 TOP 10', transform=ax.transAxes,
        ha='center', va='top', fontsize=20, color='white', fontweight='bold')
ax.text(0.5, 1.02, '통합 블루오션 점수 (수요잔차 × 공급부족지수)', transform=ax.transAxes,
        ha='center', va='top', fontsize=12, color='#cccccc')

# Legend
legend_elements = [
    mpatches.Patch(color=type_colors['골목상권'], label='골목상권', alpha=0.85),
    mpatches.Patch(color=type_colors['전통시장'], label='전통시장', alpha=0.85),
    mpatches.Patch(color=type_colors['발달상권'], label='발달상권', alpha=0.85)
]
ax.legend(handles=legend_elements, loc='lower right', frameon=True, fancybox=True,
          shadow=True, framealpha=0.9, labelcolor='white')

# Adjust spine
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_visible(False)
ax.spines['left'].set_visible(False)

plt.tight_layout()

# Save
output_path = r'C:\Users\user\Desktop\STA_track\pypjt\aicha\work\07_supply_ranking_top10.png'
plt.savefig(output_path, dpi=150, facecolor='#1a1a2e', bbox_inches='tight')
print(f"\nSaved to: {output_path}")

plt.close()
