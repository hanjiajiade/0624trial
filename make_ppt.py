# -*- coding: utf-8 -*-
"""生成外贸主题 PPT 演示文稿"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

# ============ 主题配色 ============
NAVY      = RGBColor(0x0B, 0x2A, 0x4A)   # 深海军蓝（主色）
GOLD      = RGBColor(0xC8, 0xA2, 0x5B)   # 香槟金（强调色）
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_BG  = RGBColor(0xF5, 0xF7, 0xFA)   # 浅灰蓝背景
DARK_TEXT = RGBColor(0x22, 0x2A, 0x35)   # 正文深灰
GRAY_TEXT = RGBColor(0x6B, 0x7A, 0x8F)   # 辅助灰

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

prs = Presentation()
prs.slide_width  = SLIDE_W
prs.slide_height = SLIDE_H

BLANK = prs.slide_layouts[6]  # 空白版式


# ============ 工具函数 ============
def add_rect(slide, left, top, width, height, color, line=False):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    if not line:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = color
    shape.shadow.inherit = False
    return shape


def add_text(slide, left, top, width, height, text, size=18, color=DARK_TEXT,
             bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font='微软雅黑'):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Emu(0)
    tf.margin_top = tf.margin_bottom = Emu(0)
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = font
    return tb


def add_bullets(slide, left, top, width, height, items, size=16, color=DARK_TEXT,
                bullet_color=GOLD, spacing=Pt(10)):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Emu(0)
    tf.margin_top = tf.margin_bottom = Emu(0)
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = spacing
        r1 = p.add_run()
        r1.text = '● '
        r1.font.size = Pt(size)
        r1.font.color.rgb = bullet_color
        r1.font.bold = True
        r1.font.name = '微软雅黑'
        r2 = p.add_run()
        r2.text = item
        r2.font.size = Pt(size)
        r2.font.color.rgb = color
        r2.font.name = '微软雅黑'
    return tb


def header_bar(slide, title, subtitle=None, page_no=None):
    """标准内容页页头：左侧金色竖条 + 标题 + 副标题"""
    add_rect(slide, Inches(0.6), Inches(0.55), Inches(0.08), Inches(0.55), GOLD)
    add_text(slide, Inches(0.85), Inches(0.5), Inches(10), Inches(0.6),
             title, size=26, color=NAVY, bold=True)
    if subtitle:
        add_text(slide, Inches(0.85), Inches(1.05), Inches(10), Inches(0.4),
                 subtitle, size=13, color=GRAY_TEXT)
    # 页脚
    add_rect(slide, Inches(0), Inches(7.2), SLIDE_W, Inches(0.3), NAVY)
    add_text(slide, Inches(0.6), Inches(7.22), Inches(6), Inches(0.25),
             '2026 外贸业务规划汇报', size=10, color=WHITE)
    if page_no is not None:
        add_text(slide, Inches(11.5), Inches(7.22), Inches(1.3), Inches(0.25),
                 f'{page_no:02d} / 08', size=10, color=WHITE, align=PP_ALIGN.RIGHT)


# ============ Slide 1: 封面 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, NAVY)
# 右侧装饰条
add_rect(s, Inches(11.8), 0, Inches(1.6), SLIDE_H, GOLD)
# 装饰横线
add_rect(s, Inches(1.0), Inches(3.0), Inches(1.2), Inches(0.06), GOLD)
# 主标题
add_text(s, Inches(1.0), Inches(3.15), Inches(10), Inches(1.2),
         '2026 外贸业务规划', size=54, color=WHITE, bold=True)
add_text(s, Inches(1.0), Inches(4.25), Inches(10), Inches(0.7),
         'Foreign Trade Business Plan', size=22, color=GOLD)
# 副信息
add_text(s, Inches(1.0), Inches(5.4), Inches(8), Inches(0.4),
         '拓展全球市场  ·  优化供应链  ·  提升贸易效率',
         size=14, color=RGBColor(0xB8, 0xC4, 0xD6))
add_text(s, Inches(1.0), Inches(6.3), Inches(6), Inches(0.35),
         '汇报人：业务发展部    |    2026.06',
         size=12, color=RGBColor(0x8A, 0x9A, 0xB0))


# ============ Slide 2: 目录 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
header_bar(s, '目录', 'CONTENTS', page_no=2)

contents = [
    ('01', '行业概况', 'Global Trade Overview'),
    ('02', '市场分析', 'Market Analysis'),
    ('03', '产品策略', 'Product Strategy'),
    ('04', '渠道布局', 'Channel Layout'),
    ('05', '运营计划', 'Operations Plan'),
    ('06', '风险管控', 'Risk Management'),
]
col_w = Inches(5.8)
row_h = Inches(1.5)
start_left = Inches(0.85)
start_top  = Inches(1.9)
for i, (no, cn, en) in enumerate(contents):
    col = i % 2
    row = i // 2
    left = start_left + col * (col_w + Inches(0.3))
    top  = start_top  + row * (row_h + Inches(0.15))
    # 序号块
    add_rect(s, left, top, Inches(0.9), Inches(0.9), NAVY)
    add_text(s, left, top, Inches(0.9), Inches(0.9),
             no, size=26, color=GOLD, bold=True,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    # 标题
    add_text(s, left + Inches(1.1), top + Inches(0.12), col_w - Inches(1.1), Inches(0.45),
             cn, size=18, color=NAVY, bold=True)
    add_text(s, left + Inches(1.1), top + Inches(0.55), col_w - Inches(1.1), Inches(0.35),
             en, size=11, color=GRAY_TEXT)


# ============ Slide 3: 行业概况 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, LIGHT_BG)
header_bar(s, '行业概况', 'Global Trade Overview', page_no=3)

# 三个数据卡
stats = [
    ('32.0T', '全球贸易总额（美元）', '+2.7% YoY'),
    ('5.8%',  '跨境电商年增长率',    '持续高速增长'),
    ('68%',   'RCEP 区域贸易占比',   '亚太为核心'),
]
card_w = Inches(3.7)
card_h = Inches(2.2)
card_top = Inches(1.8)
for i, (num, label, trend) in enumerate(stats):
    left = Inches(0.7) + i * (card_w + Inches(0.25))
    add_rect(s, left, card_top, card_w, card_h, WHITE)
    add_rect(s, left, card_top, card_w, Inches(0.08), GOLD)
    add_text(s, left, card_top + Inches(0.4), card_w, Inches(0.9),
             num, size=44, color=NAVY, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, left, card_top + Inches(1.3), card_w, Inches(0.4),
             label, size=14, color=DARK_TEXT, align=PP_ALIGN.CENTER)
    add_text(s, left, card_top + Inches(1.75), card_w, Inches(0.35),
             trend, size=11, color=GOLD, align=PP_ALIGN.CENTER)

# 下方要点
add_text(s, Inches(0.7), Inches(4.35), Inches(12), Inches(0.4),
         '2026 年外贸行业三大趋势', size=16, color=NAVY, bold=True)
add_bullets(s, Inches(0.7), Inches(4.85), Inches(12), Inches(2), [
    '数字化转型加速：B2B 平台与独立站成为获客主渠道，线上成交占比突破 40%',
    '区域化贸易深化：RCEP、CPTPP 等协定推动亚太区域内贸易便利化',
    '绿色贸易壁垒兴起：欧盟 CBAM 碳关税正式实施，ESG 合规成为准入门槛',
], size=14)


# ============ Slide 4: 市场分析 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
header_bar(s, '市场分析', 'Market Analysis', page_no=4)

# 左侧：目标市场
add_text(s, Inches(0.7), Inches(1.7), Inches(6), Inches(0.4),
         '目标区域市场', size=18, color=NAVY, bold=True)
markets = [
    ('东南亚',  '★★★★★', '增长最快，RCEP 关税红利'),
    ('中东',    '★★★★☆', '基建需求旺盛，利润空间大'),
    ('拉美',    '★★★★☆', '电商渗透率快速提升'),
    ('欧盟',    '★★★☆☆', '合规门槛高，客单价高'),
]
for i, (region, star, note) in enumerate(markets):
    top = Inches(2.25) + i * Inches(0.85)
    add_rect(s, Inches(0.7), top, Inches(0.06), Inches(0.7), GOLD)
    add_text(s, Inches(0.9), top, Inches(1.8), Inches(0.4),
             region, size=15, color=NAVY, bold=True)
    add_text(s, Inches(0.9), top + Inches(0.38), Inches(2), Inches(0.3),
             star, size=12, color=GOLD)
    add_text(s, Inches(3.0), top + Inches(0.1), Inches(4), Inches(0.5),
             note, size=12, color=GRAY_TEXT)

# 右侧：竞争格局
add_text(s, Inches(7.5), Inches(1.7), Inches(5.5), Inches(0.4),
         '竞争格局 SWOT', size=18, color=NAVY, bold=True)
swot = [
    ('S 优势', '供应链成熟、成本控制强、响应速度快', NAVY),
    ('W 劣势', '品牌溢价弱、海外仓布局滞后', RGBColor(0xC0, 0x39, 0x2B)),
    ('O 机会', '跨境电商政策利好、新兴市场开放', RGBColor(0x27, 0x84, 0x4B)),
    ('T 威胁', '贸易摩擦、汇率波动、关税壁垒', RGBColor(0xE0, 0x7B, 0x00)),
]
for i, (tag, desc, color) in enumerate(swot):
    top = Inches(2.25) + i * Inches(1.05)
    add_rect(s, Inches(7.5), top, Inches(1.2), Inches(0.9), color)
    add_text(s, Inches(7.5), top, Inches(1.2), Inches(0.9),
             tag, size=14, color=WHITE, bold=True,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, Inches(8.9), top + Inches(0.2), Inches(4.2), Inches(0.7),
             desc, size=12, color=DARK_TEXT, anchor=MSO_ANCHOR.MIDDLE)


# ============ Slide 5: 产品策略 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, LIGHT_BG)
header_bar(s, '产品策略', 'Product Strategy', page_no=5)

products = [
    ('核心产品', '主力出货', '高性价比工业品\n规模化生产', '占比 55%', NAVY),
    ('升级产品', '高附加值', '智能/定制化产品\n提升毛利', '占比 25%', GOLD),
    ('新品孵化', '趋势品类', '新能源配件\n绿色产品', '占比 20%', RGBColor(0x27, 0x84, 0x4B)),
]
card_w = Inches(3.9)
card_h = Inches(4.2)
card_top = Inches(1.85)
for i, (tag, sub, desc, ratio, color) in enumerate(products):
    left = Inches(0.7) + i * (card_w + Inches(0.2))
    add_rect(s, left, card_top, card_w, card_h, WHITE)
    add_rect(s, left, card_top, card_w, Inches(0.9), color)
    add_text(s, left, card_top + Inches(0.12), card_w, Inches(0.45),
             tag, size=18, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, left, card_top + Inches(0.55), card_w, Inches(0.3),
             sub, size=11, color=RGBColor(0xDD, 0xDD, 0xDD), align=PP_ALIGN.CENTER)
    add_text(s, left + Inches(0.3), card_top + Inches(1.3), card_w - Inches(0.6), Inches(1.6),
             desc, size=14, color=DARK_TEXT)
    add_rect(s, left + Inches(0.3), card_top + Inches(3.2), card_w - Inches(0.6), Inches(0.05), GOLD)
    add_text(s, left + Inches(0.3), card_top + Inches(3.35), card_w - Inches(0.6), Inches(0.5),
             ratio, size=20, color=color, bold=True, align=PP_ALIGN.CENTER)

add_text(s, Inches(0.7), Inches(6.4), Inches(12), Inches(0.4),
         '策略：稳定核心、做强升级、布局新品，形成可持续的产品矩阵',
         size=13, color=GRAY_TEXT, align=PP_ALIGN.CENTER)


# ============ Slide 6: 渠道布局 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
header_bar(s, '渠道布局', 'Channel Layout', page_no=6)

# 上：渠道占比条
add_text(s, Inches(0.7), Inches(1.7), Inches(12), Inches(0.4),
         '销售渠道结构', size=18, color=NAVY, bold=True)

channels = [
    ('B2B 平台 (Alibaba/环球资源)', 35, NAVY),
    ('跨境电商 (Amazon/独立站)',    28, GOLD),
    ('海外展会 / 直销',             22, RGBColor(0x27, 0x84, 0x4B)),
    ('传统代理商',                   15, GRAY_TEXT),
]
bar_top = Inches(2.3)
bar_left = Inches(0.7)
bar_total_w = Inches(12)
x_offset = 0
for name, pct, color in channels:
    seg_w = Emu(int(bar_total_w * (pct / 100)))
    add_rect(s, Emu(int(bar_left) + x_offset), bar_top, seg_w, Inches(0.7), color)
    if pct >= 12:
        add_text(s, Emu(int(bar_left) + x_offset), bar_top, seg_w, Inches(0.7),
                 f'{pct}%', size=16, color=WHITE, bold=True,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    x_offset += int(seg_w)

# 图例
legend_top = Inches(3.15)
for i, (name, pct, color) in enumerate(channels):
    left = Inches(0.7) + i * Inches(3.1)
    add_rect(s, left, legend_top, Inches(0.25), Inches(0.25), color)
    add_text(s, left + Inches(0.35), legend_top - Inches(0.03), Inches(2.7), Inches(0.35),
             name, size=11, color=DARK_TEXT)

# 下：渠道建设举措
add_text(s, Inches(0.7), Inches(4.0), Inches(12), Inches(0.4),
         '渠道建设重点举措', size=18, color=NAVY, bold=True)
actions = [
    ('平台深耕',  '提升 Alibaba 金牌店铺运营，P4P 投放精细化'),
    ('独立站建设', '搭建品牌官网 + Google Ads 引流，沉淀私域流量'),
    ('展会回归',  '重点参加广交会、法兰克福展，开拓欧美直客'),
    ('海外仓',    '美西 / 德国海外仓布局，实现 3 日达'),
]
for i, (title, desc) in enumerate(actions):
    col = i % 2
    row = i // 2
    left = Inches(0.7) + col * Inches(6.1)
    top  = Inches(4.5) + row * Inches(1.2)
    add_rect(s, left, top, Inches(0.06), Inches(1.0), GOLD)
    add_text(s, left + Inches(0.2), top, Inches(5.8), Inches(0.4),
             title, size=14, color=NAVY, bold=True)
    add_text(s, left + Inches(0.2), top + Inches(0.4), Inches(5.8), Inches(0.6),
             desc, size=12, color=GRAY_TEXT)


# ============ Slide 7: 运营计划 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, LIGHT_BG)
header_bar(s, '运营计划', 'Operations Plan', page_no=7)

quarters = [
    ('Q1', '夯实基础', ['完成产品认证', '平台店铺升级', '团队扩编'], NAVY),
    ('Q2', '渠道拓展', ['独立站上线',   '海外仓落地',   '春季展会'], GOLD),
    ('Q3', '放量增长', ['旺季备货',     '广告加投',     '新市场切入'], RGBColor(0x27, 0x84, 0x4B)),
    ('Q4', '收官冲刺', ['黑五圣诞大促', '年度回款',     '次年规划'], RGBColor(0xC0, 0x39, 0x2B)),
]
card_w = Inches(2.95)
card_h = Inches(4.5)
card_top = Inches(1.85)
for i, (q, theme, tasks, color) in enumerate(quarters):
    left = Inches(0.55) + i * (card_w + Inches(0.15))
    add_rect(s, left, card_top, card_w, card_h, WHITE)
    # 顶部色块
    add_rect(s, left, card_top, card_w, Inches(1.0), color)
    add_text(s, left, card_top + Inches(0.1), card_w, Inches(0.5),
             q, size=30, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, left, card_top + Inches(0.62), card_w, Inches(0.35),
             theme, size=13, color=RGBColor(0xEC, 0xEC, 0xEC), align=PP_ALIGN.CENTER)
    # 任务列表
    for j, task in enumerate(tasks):
        top = card_top + Inches(1.3) + j * Inches(0.7)
        add_rect(s, left + Inches(0.25), top + Inches(0.1), Inches(0.12), Inches(0.12), GOLD)
        add_text(s, left + Inches(0.5), top, card_w - Inches(0.7), Inches(0.5),
                 task, size=13, color=DARK_TEXT, anchor=MSO_ANCHOR.MIDDLE)

# 底部 KPI
add_rect(s, Inches(0.55), Inches(6.55), Inches(12.25), Inches(0.55), NAVY)
add_text(s, Inches(0.55), Inches(6.55), Inches(12.25), Inches(0.55),
         '年度目标：营收增长 35%  |  新增客户 500+  |  跨境电商占比提升至 40%',
         size=13, color=GOLD, bold=True,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


# ============ Slide 8: 风险管控 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
header_bar(s, '风险管控', 'Risk Management', page_no=8)

risks = [
    ('贸易政策风险', '关税调整、出口管制、制裁清单',
     '多元化市场布局 + 实时政策监控 + 法律顾问对接', RGBColor(0xC0, 0x39, 0x2B)),
    ('汇率波动风险', '汇率波动侵蚀利润、回款周期长',
     '远期结售锁汇 + 多币种结算 + 缩短账期', RGBColor(0xE0, 0x7B, 0x00)),
    ('供应链风险',   '原材料涨价、物流拥堵、产能不足',
     '多供应商备份 + 安全库存 + 海运/铁路多式联运', RGBColor(0x27, 0x84, 0x4B)),
    ('合规风险',     '产品认证、知识产权、数据隐私',
     '各国合规清单 + 专利排查 + GDPR/CBAM 专项应对', NAVY),
]
for i, (risk, impact, action, color) in enumerate(risks):
    col = i % 2
    row = i // 2
    left = Inches(0.7) + col * Inches(6.1)
    top  = Inches(1.8) + row * Inches(2.5)
    # 卡片
    add_rect(s, left, top, Inches(5.9), Inches(2.25), LIGHT_BG)
    # 左侧色条
    add_rect(s, left, top, Inches(0.1), Inches(2.25), color)
    # 风险名
    add_text(s, left + Inches(0.3), top + Inches(0.15), Inches(5.4), Inches(0.4),
             risk, size=16, color=color, bold=True)
    # 影响
    add_text(s, left + Inches(0.3), top + Inches(0.65), Inches(0.8), Inches(0.3),
             '影响', size=10, color=GRAY_TEXT)
    add_text(s, left + Inches(1.0), top + Inches(0.65), Inches(4.7), Inches(0.5),
             impact, size=11, color=DARK_TEXT)
    # 应对
    add_text(s, left + Inches(0.3), top + Inches(1.3), Inches(0.8), Inches(0.3),
             '应对', size=10, color=GRAY_TEXT)
    add_text(s, left + Inches(1.0), top + Inches(1.3), Inches(4.7), Inches(0.85),
             action, size=11, color=NAVY)


# ============ 保存 ============
out = r'E:\Alacritty\外贸业务规划.pptx'
prs.save(out)
print('saved:', out)
print('slides:', len(prs.slides._sldIdLst))
