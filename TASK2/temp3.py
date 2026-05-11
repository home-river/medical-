import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from pathlib import Path

# ===== 字体 / 字号（集中在这里统一调） =====
FONT_FAMILY_SANS = ['SimSun']  # 全局默认无衬线字体候选（按顺序回退）
FONT_SIZE_BASE = 10.5  # 全局默认字号（影响未显式指定 fontsize 的文本）
FONT_SIZE_YLABELS = 10.5  # 左侧项目标签（Y轴分类标签）字号
FONT_SIZE_XLABEL = 10.5# X轴标题字号
FONT_SIZE_TICK = 10.5  # 坐标轴刻度文字字号
FONT_SIZE_ANNOT = 10.5  # 时间点（散点上方 +xxx d）标注字号
FONT_SIZE_CAPTION = 10.5  # 底部图注字号
FONT_SIZE_TITLE = 10.5  # 图内标题字号（如果后续加 ax.set_title 使用）

FONT_PROP_CN = fm.FontProperties(family='SimSun', size=FONT_SIZE_BASE)
FONT_PROP_EN = fm.FontProperties(family='Times New Roman', size=FONT_SIZE_BASE)

plt.rcParams['font.family'] = ['Times New Roman']
plt.rcParams['font.sans-serif'] = FONT_FAMILY_SANS  # 保留为宋体，避免中文未显式指定时异常
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为方块的问题
plt.rcParams['font.size'] = FONT_SIZE_BASE  # 设置全局默认字号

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

fig, ax = plt.subplots(figsize=(12, 6))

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
ax.set_yticklabels([d[0] for d in data], fontsize=FONT_SIZE_YLABELS, fontproperties=FONT_PROP_CN)

# ===== 扩展Y轴 =====
ax.set_ylim(-0.5, len(data))

# ===== 血浆置换 =====
for x in plasma_exchange:
    ax.scatter(x, plasma_y, marker='o', color='black')
    ax.text(x, plasma_y+0.2, f"+{x}d",
            ha='center', fontsize=FONT_SIZE_ANNOT)

# ===== 依库珠单抗 =====
for x in eculizumab:
    ax.scatter(x, eculizumab_y, marker='s', color='black')
    ax.text(x, eculizumab_y+0.2, f"+{x}d",
            ha='center', fontsize=FONT_SIZE_ANNOT)

# ===== 坐标轴 =====
ax.set_xlabel("移植后时间 (d)", fontsize=FONT_SIZE_XLABEL, fontproperties=FONT_PROP_CN)
ax.set_xlim(258, 320)
ax.tick_params(axis='x', labelsize=FONT_SIZE_TICK)


# ===== 网格 =====
ax.grid(axis='x', linestyle='--', alpha=0.4)

# ===== ⭐关键：给底部留空间 =====
plt.subplots_adjust(bottom=0.2)

# ===== 图注（现在一定能显示）=====
fig.text(
    0.5, 0.05,
    "图3：患者住院期间抗感染及相关治疗时间轴",
    ha='center',
    fontsize=FONT_SIZE_CAPTION,
    fontproperties=FONT_PROP_CN
)

# ===== 导出图片 =====
output_dir = Path(__file__).resolve().parent / "output_V1"
output_dir.mkdir(parents=True, exist_ok=True)

png_path = output_dir / "infection_timeline_v4.jpg"
svg_path = output_dir / "infection_timeline_v4.svg"

plt.savefig(str(png_path), bbox_inches='tight', dpi=300, format='jpg')
plt.savefig(str(svg_path), bbox_inches='tight')

plt.show()