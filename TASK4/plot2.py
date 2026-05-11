import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from PIL import Image
import numpy as np
import os

# 设置中文字体
font_path = fm.findfont(fm.FontProperties(family='SimSun'))
font_path_en = fm.findfont(fm.FontProperties(family='Times New Roman'))
font_prop = fm.FontProperties(fname=font_path, size=10.5)
font_prop_small = fm.FontProperties(fname=font_path, size=10.5)
font_prop_title = fm.FontProperties(fname=font_path, size=10.5)
font_prop_en = fm.FontProperties(fname=font_path_en, size=10.5)

# 读取图像
pic_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'picture')
img_A = np.array(Image.open(os.path.join(pic_dir, 'MRI T1Flair.jpg')))
img_B = np.array(Image.open(os.path.join(pic_dir, 'MRI T2Flair.jpg')))
img_C = np.array(Image.open(os.path.join(pic_dir, 'CT.png')))

# 图像尺寸
h_A, w_A_ch = img_A.shape[:2]
h_B, w_B_ch = img_B.shape[:2]
h_C, w_C_ch = img_C.shape[:2]

# 统一显示高度，按比例缩放
img_scale = 0.8  # 图片缩放因子，>1放大，<1缩小，保持比例
base_display_h = 4.0  # 基准显示高度（英寸）
display_h = base_display_h * img_scale
scale_A = display_h / h_A
scale_B = display_h / h_B
scale_C = display_h / h_C
disp_w_A = w_A_ch * scale_A
disp_w_B = w_B_ch * scale_B
disp_w_C = w_C_ch * scale_C

# 间距
gap = 1.0  # 上面两张图之间的水平间距（英寸）
side_margin = 1.2  # 左右留白（英寸）
label_h = 0.25  # 角标预留高度（英寸）
label_left_offset = 0.02  # 角标向左偏移（figure比例）
top_margin = 0.1
bottom_margin = 1.2  # 留给注释和标题
row_gap = 0.3  # 上下两行之间的间距

# 画布总宽度 = 上面两张图宽度 + 间距 + 左右留白
total_w = disp_w_A + gap + disp_w_B + 2 * side_margin
# 确保底部图不超出
total_w = max(total_w, disp_w_C + 2 * side_margin)

# 画布总高度
total_h = top_margin + label_h + display_h + row_gap + label_h + display_h + bottom_margin

# 创建画布
fig = plt.figure(figsize=(total_w, total_h))

# 计算上面两张图的起始x位置，居中对齐（含左右留白）
top_row_w = disp_w_A + gap + disp_w_B
x_start_top = (total_w - top_row_w) / 2

# A图（左上）
ax_A_y = (total_h - top_margin - label_h - display_h) / total_h
ax_A = fig.add_axes([x_start_top / total_w,
                     ax_A_y,
                     disp_w_A / total_w,
                     display_h / total_h])
# B图（右上）
ax_B = fig.add_axes([(x_start_top + disp_w_A + gap) / total_w,
                     ax_A_y,
                     disp_w_B / total_w,
                     display_h / total_h])
# C图（底部居中）
x_start_C = (total_w - disp_w_C) / 2
ax_C_y = (total_h - top_margin - 2 * label_h - 2 * display_h - row_gap) / total_h
ax_C = fig.add_axes([x_start_C / total_w,
                     ax_C_y,
                     disp_w_C / total_w,
                     display_h / total_h])

# 显示图像
for ax, img in [(ax_A, img_A), (ax_B, img_B), (ax_C, img_C)]:
    ax.imshow(img)
    ax.axis('off')

# 角标放在图片外左上角（用fig.text定位）
for ax, label in [(ax_A, 'A'), (ax_B, 'B'), (ax_C, 'C')]:
    # 获取axes在figure中的位置
    pos = ax.get_position()
    fig.text(pos.x0 - label_left_offset, pos.y1 + 0.005, label,
             fontproperties=font_prop_en, fontsize=10.5,
             verticalalignment='bottom', horizontalalignment='left',
             color='black', fontweight='bold')

# 注释文字（图像下方）
anno_y = (total_h - top_margin - 2 * label_h - 2 * display_h - row_gap - 0.15) / total_h
fig.text(0.5, anno_y,
         'A：头颅MRI T1Flair；B：头颅MRI T2Flair；C：胸部CT平扫',
         fontproperties=font_prop_small, fontsize=10.5,
         ha='center', va='top', color='black')

# 底部标题
title_y = (anno_y * total_h - 0.35) / total_h
fig.text(0.5, title_y, '图2：影像学检查',
         fontproperties=font_prop_title, fontsize=10.5,
         ha='center', va='top', color='black', fontweight='bold')

# 输出到output1子文件夹
output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output2')
os.makedirs(output_dir, exist_ok=True)
fig.savefig(os.path.join(output_dir, '图2_影像学检查.jpg'), dpi=300, format='jpg')
fig.savefig(os.path.join(output_dir, '图2_影像学检查.svg'))
plt.show()