import matplotlib.pyplot as plt

# ===== 中文显示 =====
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# ===== 全局字体控制 =====
FONT_LABEL = 14      # 左侧标签
FONT_TITLE = 16      # 标题
FONT_TICK = 12       # 坐标轴
FONT_ANNOT = 12       # 时间点标注
FONT_CAPTION = 13    # 图注

# ===== 数据 =====
data = [
    ("阿昔洛韦", [(259, 261)], "tab:blue"),
    ("伏立康唑", [(259, 292)], "tab:orange"),
    ("万古霉素", [(273, 283), (311, 318)], "tab:green"),
    ("头孢哌酮舒巴坦钠", [(273, 283)], "tab:red"),
    ("复方磺胺甲噁唑", [(273, 292)], "tab:purple"),
    ("卡泊芬净", [(292, 314)], "tab:brown"),
    ("美罗培南", [(297, 318)], "tab:pink"),
    ("两性霉素B脂质体+泊沙康唑", [(314, 318)], "tab:olive")
]

plasma_exchange = [302, 306, 309, 312]
eculizumab = [306, 309, 312]

fig, ax = plt.subplots(figsize=(12, 6))

# ===== 条形图 =====
for i, (name, intervals, color) in enumerate(data):
    for start, end in intervals:
        ax.barh(i, end - start, left=start,
                color=color, edgecolor='black')

# ===== Y轴 =====
ax.set_yticks(range(len(data)))
ax.set_yticklabels([d[0] for d in data], fontsize=FONT_LABEL)

# ===== 扩展Y轴 =====
ax.set_ylim(-0.5, len(data) + 2)

# ===== 血浆置换 =====
label_x = 257

for x in plasma_exchange:
    ax.scatter(x, len(data), marker='o', color='black')
    ax.text(x, len(data)+0.2, f"+{x}d",
            ha='center', fontsize=FONT_ANNOT)

ax.text(label_x, len(data), "血浆置换",
        va='center', ha='right', fontsize=FONT_LABEL)

# ===== 依库珠单抗 =====
for x in eculizumab:
    ax.scatter(x, len(data)+1, marker='s', color='black')
    ax.text(x, len(data)+1.2, f"+{x}d",
            ha='center', fontsize=FONT_ANNOT)

ax.text(label_x, len(data)+1, "依库珠单抗",
        va='center', ha='right', fontsize=FONT_LABEL)

# ===== 坐标轴 =====
ax.set_xlabel("移植后时间 (d)", fontsize=FONT_TICK)
ax.set_xlim(258, 320)
ax.tick_params(axis='x', labelsize=FONT_TICK)

# ===== 标题 =====
ax.set_title("抗感染治疗流程图",
             fontsize=FONT_TITLE, pad=15)

# ===== 网格 =====
ax.grid(axis='x', linestyle='--', alpha=0.4)

# ===== ⭐关键：给底部留空间 =====
plt.subplots_adjust(bottom=0.22)

# ===== 图注（现在一定能显示）=====
fig.text(
    0.5, 0.05,
    "图10：患者住院期间抗感染及相关治疗时间轴",
    ha='center',
    fontsize=FONT_CAPTION
)

# ===== 导出矢量图 =====
plt.savefig("抗感染流程图.pdf", bbox_inches='tight')
plt.savefig("抗感染流程图.svg", bbox_inches='tight')

plt.show()