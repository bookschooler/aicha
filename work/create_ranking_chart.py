import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Circle
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# Set up font for Korean text
plt.rcParams['font.family'] = ['Malgun Gothic', 'AppleGothic', 'DejaVu Sans']

# Data
data = {
    'rank': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'name': [
        '성신여대입구역 4번',
        '외대앞역 1번',
        '광나루역 1번',
        '쌍문역1번\n(쌍리단길)',
        '경향신문사',
        '숭실대입구역 4번',
        '서원동상점가',
        '시청역 8번',
        '홍대소상공인상점가',
        '국기원'
    ],
    'type': [
        '골목상권', '골목상권', '골목상권', '골목상권', '골목상권',
        '골목상권', '전통시장', '발달상권', '전통시장', '골목상권'
    ],
    'pythagorean_dist': [1.2598, 1.2579, 1.2561, 1.2561, 1.2547, 1.2520, 1.2519, 1.2511, 1.2501, 1.2402],
    'residual': [3.179, 3.198, 3.136, 2.818, 2.966, 2.587, 2.890, 2.569, 3.231, 2.418],
    'supply': [0.771, 0.767, 0.766, 0.775, 0.765, 0.777, 0.764, 0.778, 0.751, 0.768]
}

df = pd.DataFrame(data)

# Color mapping for district types
color_map = {
    '골목상권': '#4ECDC4',  # teal
    '전통시장': '#FFE66D',  # yellow
    '발달상권': '#FF6B6B'   # coral
}

# Create figure
fig, ax = plt.subplots(figsize=(12, 8), facecolor='#1a1a2e')
ax.set_facecolor('#1a1a2e')

# Reverse dataframe for better visualization (top at top)
df_reversed = df.iloc[::-1].reset_index(drop=True)

# Y positions for bars
y_positions = np.arange(len(df_reversed))

# Create bars
bars = ax.barh(y_positions, df_reversed['pythagorean_dist'], height=0.65, 
               color=[color_map[t] for t in df_reversed['type']], 
               edgecolor='none', alpha=0.85)

# Add rank circles on the left
for i, (idx, row) in enumerate(df_reversed.iterrows()):
    rank = row['rank']
    ax.add_patch(Circle((1.2180, i), 0.085, color='white', alpha=0.9, zorder=10))
    ax.text(1.2180, i, str(rank), ha='center', va='center', 
            fontsize=11, fontweight='bold', color='#1a1a2e', zorder=11)

# Add district names on the left (after rank circle)
for i, (idx, row) in enumerate(df_reversed.iterrows()):
    name_text = row['name'].replace('\n', ' ')  # Replace newline for positioning
    ax.text(1.2220, i, name_text, ha='left', va='center', 
            fontsize=9.5, color='white', fontweight='500', zorder=5)

# Add scores and additional info on the right
for i, (idx, row) in enumerate(df_reversed.iterrows()):
    # Score on the right of bar
    score_text = f"점수: {row['pythagorean_dist']:.4f}"
    ax.text(row['pythagorean_dist'] + 0.0008, i + 0.22, score_text, 
            ha='left', va='bottom', fontsize=8.5, color='white', fontweight='bold')
    
    # Additional info below district name
    info_text = f"잔차: +{row['residual']:.2f} | 공급부족: {row['supply']:.2f}"
    ax.text(1.2220, i - 0.18, info_text, ha='left', va='top', 
            fontsize=7.5, color='#B0B0B0', alpha=0.8)

# Set x-axis limits
ax.set_xlim(1.215, 1.265)
ax.set_ylim(-0.8, len(df_reversed) - 0.2)

# Add gridlines (subtle)
ax.grid(axis='x', alpha=0.15, color='white', linestyle='-', linewidth=0.5)
ax.set_axisbelow(True)

# Remove y-axis ticks and labels
ax.set_yticks([])

# Customize x-axis
ax.set_xlabel('통합 블루오션 점수', fontsize=9, color='#B0B0B0', labelpad=10)
ax.tick_params(axis='x', labelsize=8, colors='#B0B0B0')
ax.spines['left'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.spines['bottom'].set_color('#404040')
ax.spines['bottom'].set_linewidth(0.5)

# Title and subtitle
fig.suptitle('블루오션 상권 TOP 10', fontsize=24, fontweight='bold', 
             color='white', y=0.98)
ax.text(0.5, 0.94, '통합 블루오션 점수 (수요잔차 × 공급부족지수)', 
        transform=fig.transFigure, ha='center', fontsize=11, 
        color='#999999', style='italic')

# Create legend
legend_elements = [
    mpatches.Patch(facecolor='#4ECDC4', alpha=0.85, label='골목상권', edgecolor='none'),
    mpatches.Patch(facecolor='#FFE66D', alpha=0.85, label='전통시장', edgecolor='none'),
    mpatches.Patch(facecolor='#FF6B6B', alpha=0.85, label='발달상권', edgecolor='none')
]
legend = ax.legend(handles=legend_elements, loc='upper right', 
                   fontsize=9, framealpha=0.95, facecolor='#2a2a3e',
                   edgecolor='#404040', frameon=True)
plt.setp(legend.get_texts(), color='white')

# Adjust layout
plt.tight_layout(rect=[0, 0, 1, 0.95])

# Save figure
output_path = '/sessions/brave-blissful-goodall/mnt/aicha/work/07_supply_ranking_top10.png'
plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='#1a1a2e')
print(f"Chart saved to: {output_path}")
plt.close()

print("Chart creation completed successfully!")
