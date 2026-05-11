import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import re
from pathlib import Path

# ===== 全局风格设置：尽量接近你给的参考图 =====
FONT_SIZE_BASE = 10.5
FONT_PROP_CN = fm.FontProperties(family='SimSun', size=FONT_SIZE_BASE)
FONT_PROP_EN = fm.FontProperties(family='Times New Roman', size=FONT_SIZE_BASE)

plt.rcParams['font.family'] = ['Times New Roman']
plt.rcParams['font.sans-serif'] = ['SimSun']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = FONT_SIZE_BASE

# ===== 1. 读取同文件夹下 Excel 文件 =====
script_dir = Path(__file__).parent
file_path = script_dir / "数据259-318.xlsx"

if not file_path.exists():
    raise FileNotFoundError(f"未找到文件: {file_path}")

df = pd.read_excel(file_path)

# ===== 2. 提取第一列中的天数，例如 +259d -> 259 =====
def extract_day(x):
    if pd.isna(x):
        return None
    m = re.search(r'(\d+)', str(x))
    return int(m.group(1)) if m else None

df['day'] = df.iloc[:, 0].apply(extract_day)

# ===== 3. 筛选从 256 天开始 =====
df = df[df['day'] >= 256].copy()
df = df.sort_values('day')

# ===== 4. 读取各列 =====
WBC = df['白细胞计数（WBC）']
NEUT = df['中性粒细胞计数（NEUT）']
Hb = df['血红蛋白(Hb）']
Plt = df['血小板（Plt）']
LDH = df['乳酸脱氢酶（LDH）']
AST = df['天门冬氨酸氨基转移酶（AST）']
ALT = df['丙氨酸氨基转移酶（ALT）']
Ccr = df['内生肌酐清除率（Ccr）']
x = df['day']

# ===== 5. 颜色：参考图那种浅紫/浅红 =====
c_red = '#c89a9a'
c_blue = '#9aa7cf'

# ===== 6. 统一美化函数 =====
def style_ax(ax, xlim=(260, 320), xticks=(260, 280, 300, 320)):
    # 只保留左边和下边框
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_linewidth(1.2)
    ax.spines['bottom'].set_linewidth(1.2)

    # 刻度风格
    ax.tick_params(axis='both', which='major', direction='out',
                   length=4, width=1.0, labelsize=FONT_SIZE_BASE, pad=2)

    ax.set_xlim(*xlim)
    ax.set_xticks(list(xticks))

    # 不要网格
    ax.grid(False)

    # x轴标签
    ax.set_xlabel('时间', fontsize=FONT_SIZE_BASE, labelpad=2, fontproperties=FONT_PROP_CN)

def add_bottom_caption(ax, text):
    # 把“图4 …”这种标题放到图下方
    ax.text(0.5, -0.33, text, transform=ax.transAxes,
            ha='center', va='top', fontsize=FONT_SIZE_BASE, fontproperties=FONT_PROP_CN)

def add_unit_text(ax, text):
    # 参考图里单位放在左上角附近
    ax.text(-0.12, 1.02, text, transform=ax.transAxes,
            ha='left', va='bottom', fontsize=FONT_SIZE_BASE, fontproperties=FONT_PROP_EN)

# ===== 7. 画布布局 =====
fig, axes = plt.subplots(3, 2, figsize=(8.2, 10.2))
plt.subplots_adjust(wspace=0.55, hspace=0.95)

# ---------------- 图4：WBC + NEUT ----------------
ax = axes[0, 0]
ax.plot(x, WBC, color=c_red, linewidth=1.1, label='WBC')
ax.plot(x, NEUT, color=c_blue, linewidth=1.1, label='NEUT')
style_ax(ax)
ax.set_ylim(0, 80)
ax.set_yticks([0, 20, 40, 60, 80])
add_unit_text(ax, r'10$^9$/L')
ax.legend(loc='upper right', frameon=False,
          prop=FONT_PROP_EN, handlelength=1.0, borderpad=0.2, labelspacing=0.3)
add_bottom_caption(ax, '图4 白细胞计数（WBC）和中性粒细胞计数（NEUT）')

# ---------------- 图5：Hb ----------------
ax = axes[0, 1]
ax.plot(x, Hb, color=c_red, linewidth=1.1, label='Hb')
style_ax(ax)
ax.set_ylim(0, 150)
ax.set_yticks([0, 50, 100, 150])
add_unit_text(ax, 'g/L')
ax.legend(loc='upper right', frameon=False,
          prop=FONT_PROP_EN, handlelength=1.0, borderpad=0.2, labelspacing=0.3)
add_bottom_caption(ax, '图5 血红蛋白（Hb）')

# ---------------- 图6：Plt ----------------
ax = axes[1, 0]
ax.plot(x, Plt, color=c_red, linewidth=1.1, label='Plt')
style_ax(ax)
ax.set_ylim(0, 300)
ax.set_yticks([0, 100, 200, 300])
add_unit_text(ax, r'10$^9$/L')
ax.legend(loc='upper right', frameon=False,
          prop=FONT_PROP_EN, handlelength=1.0, borderpad=0.2, labelspacing=0.3)
add_bottom_caption(ax, '图6 血小板（Plt）')

# ---------------- 图7：AST + ALT ----------------
ax = axes[1, 1]
ax.plot(x, ALT, color=c_blue, linewidth=1.1, label='ALT')
ax.plot(x, AST, color=c_red, linewidth=1.1, label='AST')
style_ax(ax)
ax.set_ylim(0, 250)
ax.set_yticks([0, 50, 100, 150, 200, 250])
add_unit_text(ax, 'U/L')
ax.legend(loc='upper right', frameon=False,
          prop=FONT_PROP_EN, handlelength=1.0, borderpad=0.2, labelspacing=0.3)
add_bottom_caption(ax, '图7 天门冬氨酸氨基转移酶（AST）\n和丙氨酸氨基转移酶（ALT）')

# ---------------- 图8：Ccr ----------------
ax = axes[2, 0]
ax.plot(x, Ccr, color=c_red, linewidth=1.1, label='Ccr')
style_ax(ax)
ax.set_ylim(0, 80)
ax.set_yticks([0, 20, 40, 60, 80])
add_unit_text(ax, 'ml/min')
ax.legend(loc='upper right', frameon=False,
          prop=FONT_PROP_EN, handlelength=1.0, borderpad=0.2, labelspacing=0.3)
add_bottom_caption(ax, '图8 内生肌酐清除率')

# ---------------- 图9：LDH ----------------
ax = axes[2, 1]
ax.plot(x, LDH, color=c_red, linewidth=1.1, label='LDH')
style_ax(ax)
ax.set_ylim(0, 2000)
ax.set_yticks([0, 500, 1000, 1500, 2000])
add_unit_text(ax, 'U/L')
ax.legend(loc='upper right', frameon=False,
          prop=FONT_PROP_EN, handlelength=1.0, borderpad=0.2, labelspacing=0.3)
add_bottom_caption(ax, '图9 乳酸脱氢酶')

# ===== 8. 总标题 =====
fig.text(0.03, 0.985, '1.2 实验室及器械检查', ha='left', va='top', fontsize=FONT_SIZE_BASE, fontproperties=FONT_PROP_CN)

# ===== 9. 保存与显示 =====
output_path = script_dir / "医学指标趋势图_参考风格.jpg"
plt.savefig(output_path, dpi=600, bbox_inches='tight', format='jpg')
plt.show()

print(f"绘图完成，已保存为：{output_path}")