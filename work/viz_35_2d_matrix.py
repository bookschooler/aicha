#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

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

# Read data
csv_path = r'C:\Users\user\Desktop\STA_track\pypjt\aicha\work\34_district_residuals.csv'
df = pd.read_csv(csv_path)

print("Columns:", df.columns.tolist())
print("\nFirst 3 rows:")
print(df.head(3))
print("\nShape:", df.shape)

# Create quadrant based on residual_latest and supply_shortage
# Cutoffs: x=0 (vertical), y=0.5 (horizontal)
def assign_quadrant(row):
    x = row['residual_latest']
    y = row['supply_shortage']

    if x >= 0 and y >= 0.5:
        return 'Q1_검증시장공백'
    elif x < 0 and y >= 0.5:
        return 'Q2_잠재수요미실현'
    elif x < 0 and y < 0.5:
        return 'Q3_저성과포화'
    elif x >= 0 and y < 0.5:
        return 'Q4_레드오션'

df['사분면'] = df.apply(assign_quadrant, axis=1)

print("\nUnique quadrants:", df['사분면'].unique())
print("\nQuadrant counts:")
print(df['사분면'].value_counts())

# Define colors and properties
quadrant_colors = {
    'Q1_검증시장공백': '#2471A3',
    'Q2_잠재수요미실현': '#E74C3C',
    'Q3_저성과포화': '#AAB7B8',
    'Q4_레드오션': '#717D7E'
}

quadrant_sizes = {
    'Q1_검증시장공백': 50,
    'Q2_잠재수요미실현': 50,
    'Q3_저성과포화': 15,
    'Q4_레드오션': 15
}

quadrant_alphas = {
    'Q1_검증시장공백': 0.75,
    'Q2_잠재수요미실현': 0.75,
    'Q3_저성과포화': 0.35,
    'Q4_레드오션': 0.25
}

quadrant_zorders = {
    'Q1_검증시장공백': 3,
    'Q2_잠재수요미실현': 3,
    'Q3_저성과포화': 2,
    'Q4_레드오션': 1
}

# Create figure
fig, ax = plt.subplots(figsize=(12, 9), facecolor='white', dpi=150)

# Plot each quadrant
for quadrant in ['Q4_레드오션', 'Q3_저성과포화', 'Q2_잠재수요미실현', 'Q1_검증시장공백']:
    quad_data = df[df['사분면'] == quadrant]
    ax.scatter(
        quad_data['residual_latest'],
        quad_data['supply_shortage'],
        color=quadrant_colors[quadrant],
        s=quadrant_sizes[quadrant],
        alpha=quadrant_alphas[quadrant],
        zorder=quadrant_zorders[quadrant],
        label=quadrant
    )

# Add quadrant lines
ax.axvline(x=0, color='gray', linestyle='--', linewidth=1.5, alpha=0.6, zorder=0)
ax.axhline(y=0.5, color='gray', linestyle='--', linewidth=1.5, alpha=0.6, zorder=0)

# Set labels and title
ax.set_xlabel('OOF 잔차 (수요 대비 저평가 ← → 수요 대비 과평가)', fontsize=12)
ax.set_ylabel('복합 공급부족지수', fontsize=12)
ax.set_title('서울 찻집 블루오션 2D 매트릭스', fontsize=16, fontweight='bold')

# Add subtitle
ax.text(0.5, 1.08, '수요 잔차 × 공급부족지수 기반 사분면 분류',
        transform=ax.transAxes, ha='center', fontsize=12, color='gray')

# Add quadrant labels
quad_labels = {
    'Q1_검증시장공백': ('Q1\n검증시장공백\n(475개, 45.8%)', '#2471A3', 11),
    'Q2_잠재수요미실현': ('Q2\n잠재수요미실현\n(444개, 42.8%)', '#E74C3C', 11),
    'Q4_레드오션': ('Q4\n레드오션\n(77개, 7.4%)', '#717D7E', 10),
    'Q3_저성과포화': ('Q3\n저성과포화\n(40개, 3.9%)', '#AAB7B8', 10)
}

# Top-right (Q1)
ax.text(0.95, 0.95, quad_labels['Q1_검증시장공백'][0],
        transform=ax.transAxes, ha='right', va='top', fontsize=quad_labels['Q1_검증시장공백'][2],
        color=quad_labels['Q1_검증시장공백'][1], fontweight='bold')

# Top-left (Q2)
ax.text(0.05, 0.95, quad_labels['Q2_잠재수요미실현'][0],
        transform=ax.transAxes, ha='left', va='top', fontsize=quad_labels['Q2_잠재수요미실현'][2],
        color=quad_labels['Q2_잠재수요미실현'][1], fontweight='bold')

# Bottom-right (Q4)
ax.text(0.95, 0.05, quad_labels['Q4_레드오션'][0],
        transform=ax.transAxes, ha='right', va='bottom', fontsize=quad_labels['Q4_레드오션'][2],
        color=quad_labels['Q4_레드오션'][1], fontweight='bold')

# Bottom-left (Q3)
ax.text(0.05, 0.05, quad_labels['Q3_저성과포화'][0],
        transform=ax.transAxes, ha='left', va='bottom', fontsize=quad_labels['Q3_저성과포화'][2],
        color=quad_labels['Q3_저성과포화'][1], fontweight='bold')

# Get top 5 for Q1 and Q2 by residual_latest and supply_pct respectively
q1_data = df[df['사분면'] == 'Q1_검증시장공백'].nlargest(5, 'residual_latest')
q2_data = df[df['사분면'] == 'Q2_잠재수요미실현'].nlargest(5, 'supply_shortage')

# Label top points
top_points = pd.concat([q1_data, q2_data])
for idx, row in top_points.iterrows():
    name = row['상권_코드_명']
    x = row['residual_latest']
    y = row['supply_shortage']
    ax.annotate(name, xy=(x, y), xytext=(5, 5), textcoords='offset points',
                fontsize=8, alpha=0.7, bbox=dict(boxstyle='round,pad=0.3',
                facecolor='white', alpha=0.5, edgecolor='none'))

# Legend
ax.legend(loc='lower right', frameon=True, fancybox=True, shadow=True)

# Adjust layout
plt.tight_layout()

# Save
output_path = r'C:\Users\user\Desktop\STA_track\pypjt\aicha\work\35_2d_matrix.png'
plt.savefig(output_path, dpi=150, facecolor='white', bbox_inches='tight')
print(f"\nSaved to: {output_path}")

plt.close()
