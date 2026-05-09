import matplotlib.pyplot as plt
from pathlib import Path

# ===== 中文显示 =====
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# ===== 全局字体控制 =====
FONT_LABEL = 12      # 左侧标签
FONT_TITLE = 18      # 标题
FONT_TICK = 12       # 坐标轴
FONT_ANNOT = 11       # 时间点标注
FONT_CAPTION = 12    # 图注

# ===== 数据 =====
data = [
    ("阿昔洛韦", [(259, 261)], "tab:blue"),
    ("伏立康唑", [(259, 292)], "tab:orange"),
    ("万古霉素", [(273, 283), (311, 318)], "tab:green"),
    ("头孢哌酮舒巴坦钠", [(273, 283)], "tab:red"),
    ("复方磺胺甲噁唑", [(273, 292)], "tab:purple"),
    ("卡泊芬净", [(292, 314)], "tab:brown"),
    ("美罗培南", [(297, 318)], "tab:pink"),
    ("两性霉素B脂质体", [(314, 318)], "tab:olive"),
    ("泊沙康唑", [(314, 318)], "tab:cyan"),
    ("血浆置换", [], None),
    ("依库珠单抗", [], None)
]

plasma_exchange = [302, 306, 309, 312]
eculizumab = [306, 309, 312]

fig, ax = plt.subplots(figsize=(12, 8))

plasma_y = len(data) - 2
eculizumab_y = len(data) - 1

# ===== 条形图 =====
for i, (name, intervals, color) in enumerate(data):
    if not intervals:
        continue
    for start, end in intervals:
        ax.barh(i, end - start, left=start,
                color=color, edgecolor='black')

# ===== Y轴 =====
ax.set_yticks(range(len(data)))
ax.set_yticklabels([d[0] for d in data], fontsize=FONT_LABEL)

# ===== 扩展Y轴 =====
ax.set_ylim(-0.5, len(data) + 0.3)

# ===== 血浆置换 =====
for x in plasma_exchange:
    ax.scatter(x, plasma_y, marker='o', color='black')
    ax.text(x, plasma_y+0.2, f"+{x}d",
            ha='center', fontsize=FONT_ANNOT)

# ===== 依库珠单抗 =====
for x in eculizumab:
    ax.scatter(x, eculizumab_y, marker='s', color='black')
    ax.text(x, eculizumab_y+0.2, f"+{x}d",
            ha='center', fontsize=FONT_ANNOT)

# ===== 坐标轴 =====
ax.set_xlabel("移植后时间 (d)", fontsize=FONT_TICK)
ax.set_xlim(258, 320)
ax.tick_params(axis='x', labelsize=FONT_TICK)


# ===== 网格 =====
ax.grid(axis='x', linestyle='--', alpha=0.4)

# ===== ⭐关键：给底部留空间 =====
plt.subplots_adjust(bottom=0.15)

# ===== 图注（现在一定能显示）=====
fig.text(
    0.5, 0.05,
    "图3：患者住院期间抗感染及相关治疗时间轴",
    ha='center',
    fontsize=FONT_CAPTION
)

# ===== 导出图片 =====
output_dir = Path(__file__).resolve().parent / "output_V1"
output_dir.mkdir(parents=True, exist_ok=True)

png_path = output_dir / "infection_timeline_v4.png"
svg_path = output_dir / "infection_timeline_v4.svg"

plt.savefig(str(png_path), bbox_inches='tight', dpi=300)
plt.savefig(str(svg_path), bbox_inches='tight')

plt.show()