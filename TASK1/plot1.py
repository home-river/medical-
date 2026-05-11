import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import re
from pathlib import Path

# =========================
# 全局设置
# =========================
FONT_FAMILY_SANS = ['SimSun']  # 全局默认无衬线字体候选（按顺序回退）
FONT_SIZE_BASE = 10.5  # 全局默认字号（影响未显式指定 fontsize 的文本）
FONT_SIZE_LABEL = 10.5  # 坐标轴标签 / y轴标题 等字号
FONT_SIZE_TICK = 10.5  # 坐标轴刻度文字字号
FONT_SIZE_LEGEND = 10.5  # 图例文字字号
FONT_SIZE_PANEL_LETTER = 10.5  # 分图角标（A-F）字号
FONT_SIZE_CAPTION = 10.5  # 底部图注（说明文字）字号
FONT_SIZE_FIG_TITLE = 10.5  # 底部总标题（如“图1. ...”）字号

FONT_PROP_CN = fm.FontProperties(family='SimSun', size=FONT_SIZE_BASE)
FONT_PROP_EN = fm.FontProperties(family='Times New Roman', size=FONT_SIZE_BASE)

plt.rcParams['font.family'] = ['Times New Roman']
plt.rcParams['font.sans-serif'] = FONT_FAMILY_SANS  # 保留为宋体，避免中文未显式指定时异常
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为方块的问题
plt.rcParams['font.size'] = FONT_SIZE_BASE  # 设置全局默认字号

# =========================
# 路径
# =========================
script_dir = Path(__file__).parent
file_path = script_dir / "数据259-318.xlsx"
output_root = script_dir / "方案2_期刊式分图标注"

if not file_path.exists():
    raise FileNotFoundError(f"未找到文件: {file_path}")

output_root.mkdir(exist_ok=True)

# =========================
# 读取数据
# =========================
df = pd.read_excel(file_path)

def extract_day(x):
    if pd.isna(x):
        return None
    m = re.search(r'(\d+)', str(x))
    return int(m.group(1)) if m else None

df['day'] = df.iloc[:, 0].apply(extract_day)
df = df[df['day'] >= 256].copy()
df = df.sort_values('day')

# =========================
# 列名
# =========================
col_wbc = '白细胞计数（WBC）'
col_neut = '中性粒细胞计数（NEUT）'
col_hb = '血红蛋白(Hb）'
col_plt = '血小板（Plt）'
col_ldh = '乳酸脱氢酶（LDH）'
col_ast = '天门冬氨酸氨基转移酶（AST）'
col_alt = '丙氨酸氨基转移酶（ALT）'
col_ccr = '内生肌酐清除率（Ccr）'

required_cols = [col_wbc, col_neut, col_hb, col_plt, col_ldh, col_ast, col_alt, col_ccr]
for c in required_cols:
    if c not in df.columns:
        raise KeyError(f"缺少列名: {c}\n当前列名为:\n{df.columns.tolist()}")

for c in required_cols:
    df[c] = pd.to_numeric(df[c], errors='coerce')

x = df['day']
WBC = df[col_wbc]
NEUT = df[col_neut]
Hb = df[col_hb]
Plt = df[col_plt]
LDH = df[col_ldh]
AST = df[col_ast]
ALT = df[col_alt]
Ccr = df[col_ccr]

# =========================
# 配色
# =========================
c_red = '#c89a9a'
c_blue = '#8ea0cf'

# =========================
# 通用函数
# =========================
def style_ax(ax, xlim=(260, 320), xticks=(260, 280, 300, 320)):
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_linewidth(1.2)
    ax.spines['bottom'].set_linewidth(1.2)
    ax.tick_params(
        axis='both',
        which='major',
        direction='out',
        length=4,
        width=1.0,
        labelsize=FONT_SIZE_TICK,
        pad=2
    )
    ax.set_xlim(*xlim)
    ax.set_xticks(list(xticks))
    ax.grid(False)
    ax.set_xlabel('时间 (d)', fontsize=FONT_SIZE_LABEL, fontproperties=FONT_PROP_CN)

def plot_series_with_points(ax, x, y, color, label=None, lw=1.1, ms=2.8):
    mask = (~pd.isna(x)) & (~pd.isna(y))
    ax.plot(x[mask], y[mask], color=color, linewidth=lw, label=label)
    ax.plot(x[mask], y[mask], linestyle='None', marker='o', markersize=ms, color=color)

def add_panel_letter(ax, letter, x=-0.18, y=1.06):
    ax.text(
        x, y, letter,
        transform=ax.transAxes,
        ha='left',
        va='bottom',
        fontsize=FONT_SIZE_PANEL_LETTER,
        fontproperties=FONT_PROP_EN,
        fontweight='bold',
        clip_on=False
    )

def add_legend(ax):
    ax.legend(
        loc='upper right',
        bbox_to_anchor=(1.05, 1.08),
        frameon=False,
        prop=FONT_PROP_EN,
        handlelength=1.0,
        borderaxespad=0
    )

# =========================
# 开始绘图
# =========================
fig, axes = plt.subplots(3, 2, figsize=(8.5, 11))

plt.subplots_adjust(
    left=0.12,
    right=0.97,
    top=0.96,
    bottom=0.18,
    wspace=0.38,
    hspace=0.90
)

letters = ['A', 'B', 'C', 'D', 'E', 'F']

# =========================
# A：WBC + NEUT
# =========================
ax = axes[0, 0]
plot_series_with_points(ax, x, WBC, c_red, 'WBC')
plot_series_with_points(ax, x, NEUT, c_blue, 'NEUT')
style_ax(ax)
ax.set_ylim(0, 80)
ax.set_yticks([0, 20, 40, 60, 80])
ax.set_ylabel('计数 (10$^9$/L)', fontsize=FONT_SIZE_LABEL, fontproperties=FONT_PROP_CN)
add_legend(ax)
add_panel_letter(ax, letters[0])

# =========================
# B：Hb
# =========================
ax = axes[0, 1]
plot_series_with_points(ax, x, Hb, c_red, 'Hb')
style_ax(ax)
ax.set_ylim(0, 150)
ax.set_yticks([0, 50, 100, 150])
ax.set_ylabel('Hb (g/L)', fontsize=FONT_SIZE_LABEL, fontproperties=FONT_PROP_EN)
add_legend(ax)
add_panel_letter(ax, letters[1])

# =========================
# C：Plt
# =========================
ax = axes[1, 0]
plot_series_with_points(ax, x, Plt, c_red, 'Plt')
style_ax(ax)
ax.set_ylim(0, 300)
ax.set_yticks([0, 100, 200, 300])
ax.set_ylabel('Plt (10$^9$/L)', fontsize=FONT_SIZE_LABEL, fontproperties=FONT_PROP_EN)
add_legend(ax)
add_panel_letter(ax, letters[2])

# =========================
# D：AST + ALT
# =========================
ax = axes[1, 1]
plot_series_with_points(ax, x, ALT, c_blue, 'ALT')
plot_series_with_points(ax, x, AST, c_red, 'AST')
style_ax(ax)
ax.set_ylim(0, 250)
ax.set_yticks([0, 50, 100, 150, 200, 250])
ax.set_ylabel('AST / ALT (U/L)', fontsize=FONT_SIZE_LABEL, fontproperties=FONT_PROP_EN)
add_legend(ax)
add_panel_letter(ax, letters[3])

# =========================
# E：Ccr
# =========================
ax = axes[2, 0]
plot_series_with_points(ax, x, Ccr, c_red, 'Ccr')
style_ax(ax)
ax.set_ylim(0, 80)
ax.set_yticks([0, 20, 40, 60, 80])
ax.set_ylabel('Ccr (mL/min)', fontsize=FONT_SIZE_LABEL, fontproperties=FONT_PROP_EN)
add_legend(ax)
add_panel_letter(ax, letters[4])

# =========================
# F：LDH
# =========================
ax = axes[2, 1]
plot_series_with_points(ax, x, LDH, c_red, 'LDH')
style_ax(ax)
ax.set_ylim(0, 2000)
ax.set_yticks([0, 500, 1000, 1500, 2000])
ax.set_ylabel('LDH (U/L)', fontsize=FONT_SIZE_LABEL, fontproperties=FONT_PROP_EN)
add_legend(ax)
add_panel_letter(ax, letters[5])

# =========================
# 底部总图注保持不变
# =========================
fig.text(
    0.5, 0.075,
    'A：白细胞计数（WBC）和中性粒细胞计数（NEUT）；'
    'B：血红蛋白（Hb）；'
    'C：血小板（Plt）；',
    ha='center', va='bottom', fontsize=FONT_SIZE_CAPTION, fontproperties=FONT_PROP_CN
)

fig.text(
    0.5, 0.045,
    'D：天门冬氨酸氨基转移酶（AST）和丙氨酸氨基转移酶（ALT）；'
    'E：内生肌酐清除率（Ccr）；'
    'F：乳酸脱氢酶（LDH）。',
    ha='center', va='bottom', fontsize=FONT_SIZE_CAPTION, fontproperties=FONT_PROP_CN
)

fig.text(
    0.5, 0.018,
    '图1. 实验室检查指标变化趋势',
    ha='center', va='bottom', fontsize=FONT_SIZE_FIG_TITLE, fontproperties=FONT_PROP_CN
)

# =========================
# 保存
# =========================
file_png = output_root / '图1_实验室检查指标变化趋势.jpg'
file_svg = output_root / '图1_实验室检查指标变化趋势.svg'

plt.savefig(file_png, dpi=600, bbox_inches='tight', format='jpg')
plt.savefig(file_svg, bbox_inches='tight')
plt.show()

print(f"已完成，输出文件夹：{output_root}")
print(f"JPG文件：{file_png}")
print(f"SVG文件：{file_svg}")
