import matplotlib.pyplot as plt
import matplotlib.patheffects as pe

# ===== 中文显示 =====
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# ===== 全局参数（集中控制）=====
FONT_LABEL = 11      # Y轴药物名称等“标签文本”的字号
FONT_TITLE = 16      # 主标题字号（如后续添加 ax.set_title 时使用）
FONT_TICK = 10       # 坐标轴刻度（tick）文字字号
FONT_ANNOT = 9       # 条形内部/外部标注（如“+259d–+261d”）字号
FONT_CAPTION = 10    # 图注/说明文字字号（如后续添加 fig.text 时使用）

BAR_HEIGHT = 0.8     # 条形图每一条 bar 的高度（越大越“粗”）
TEXT_OFFSET = 0.5    # 外部标注与条形端点的水平间距（数据单位：天）
TEXT_OFFSET_OVERFLOW_LEFT = 1.5  # 右侧越界后，标注放到条形左侧时与端点的水平间距（数据单位：天）
Y_OFFSET = 0.25      # 事件点（scatter）上方文字的垂直偏移（y 方向数据单位）

FIG_SIZE = (12, 6)   # 画布尺寸（英寸），影响整体布局与字体相对观感
X_LIM = (258, 320)   # X轴范围（天数区间），用于统一裁剪与越界判断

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

# ===== 创建画布 =====
fig, ax = plt.subplots(figsize=FIG_SIZE)
ax.set_xlim(*X_LIM)

texts_to_adjust = []

# ===== 条形图 =====
for i, (name, intervals, color) in enumerate(data):
    for start, end in intervals:
        length = end - start
        center = (start + end) / 2
        label = f"+{start}d–+{end}d"

        ax.barh(i, length, left=start,
                height=BAR_HEIGHT,
                color=color)

        if length >= 6:
            # ===== 内部标注 =====
            ax.text(center, i,
                    label,
                    fontsize=FONT_ANNOT,
                    ha='center', va='center',
                    color='white')
        else:
            # ===== 初始放右侧 =====
            t = ax.text(end + TEXT_OFFSET, i,
                        label,
                        fontsize=FONT_ANNOT,
                        va='center',
                        ha='left',
                        )
            texts_to_adjust.append((t, start, end, i))

# ===== 渲染（获取bbox）=====
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
inv = ax.transData.inverted()

xmin, xmax = ax.get_xlim()

# ===== 自动排版核心 =====
for t, start, end, i in texts_to_adjust:
    bbox = t.get_window_extent(renderer=renderer)
    bbox_data = inv.transform(bbox)

    x_left = bbox_data[0][0]
    x_right = bbox_data[1][0]

    # ===== ① 右侧越界 → 放左边 =====
    if x_right > xmax:
        t.set_x(end - TEXT_OFFSET_OVERFLOW_LEFT)
        t.set_ha('right')

        fig.canvas.draw()
        bbox = t.get_window_extent(renderer=renderer)
        bbox_data = inv.transform(bbox)

        x_left = bbox_data[0][0]

        # ===== ② 左侧撞条 → 再往左推 =====
        if x_left < start:
            shift = start - x_left + 0.3
            t.set_x(t.get_position()[0] - shift)

# ===== Y轴 =====
ax.set_yticks(range(len(data)))
ax.set_yticklabels([d[0] for d in data],
                   fontsize=FONT_LABEL,
                   fontweight='bold')

ax.set_ylim(-0.5, len(data) + 2)

# ===== 血浆置换 =====
label_x = X_LIM[0] - 1

for x in plasma_exchange:
    ax.scatter(x, len(data), marker='o', color='black')
    ax.text(x, len(data)+Y_OFFSET, f"+{x}d",
            ha='center',
            fontsize=FONT_ANNOT,
            fontweight='bold')

ax.text(label_x, len(data), "血浆置换",
        va='center', ha='right',
        fontsize=FONT_LABEL,
        fontweight='bold')

# ===== 依库珠单抗 =====
for x in eculizumab:
    ax.scatter(x, len(data)+1, marker='s', color='black')
    ax.text(x, len(data)+1+Y_OFFSET, f"+{x}d",
            ha='center',
            fontsize=FONT_ANNOT,
            fontweight='bold')

ax.text(label_x, len(data)+1, "依库珠单抗",
        va='center', ha='right',
        fontsize=FONT_LABEL,
        fontweight='bold')

# ===== 坐标轴 =====
ax.set_xlabel("移植后时间 (d)",
              fontsize=FONT_TICK,
              fontweight='bold')

ax.tick_params(axis='x', labelsize=FONT_TICK)

# ===== 标题 =====
ax.set_title("抗感染治疗流程图",
             fontsize=FONT_TITLE,
             fontweight='bold',
             pad=15)

# ===== 网格 =====
ax.grid(axis='x', linestyle='--', alpha=0.4)

# ===== 图注 =====
plt.subplots_adjust(bottom=0.22)

fig.text(
    0.5, 0.05,
    "图10：患者住院期间抗感染及相关治疗时间轴。横轴为移植后天数，条形长度表示用药持续时间；图标分别表示血浆置换和依库珠单抗的实施时间点",
    ha='center',
    fontsize=FONT_CAPTION
)

# ===== 导出 =====
plt.savefig("抗感染流程图_终极自动排版.pdf", bbox_inches='tight')
plt.savefig("抗感染流程图_终极自动排版.svg", bbox_inches='tight')

plt.show()