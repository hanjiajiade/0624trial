# -*- coding: utf-8 -*-
"""外贸主题 PPT v3 —— 集成字体自动检查与回退"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

from font_check import FontResolver

# ============ 字体自动解析 ============
fr = FontResolver()

# 按角色定义候选链：优先 → 兜底
F_TITLE   = fr.pick('思源宋体', '方正粗雅宋', '华文中宋', '宋体')          # 中文衬线大标题
F_HEAD    = fr.pick('微软雅黑', 'Microsoft YaHei', '等线', 'DengXian')     # 中文无衬线小标题/正文
F_BODY    = F_HEAD                                                          # 中文正文
F_NUM     = fr.pick('Impact', 'Arial Black', 'Bahnschrift')                 # 数字
F_EN_BOLD = fr.pick('Arial Black', 'Impact')                                # 英文加粗标签
F_EN      = fr.pick('Bahnschrift', 'Arial', 'Segoe UI')                     # 英文小标签
F_SERIF_EN = fr.pick('Georgia', 'Times New Roman')                          # 英文衬线（备用）

print('=== 字体解析结果 ===')
print(f'  中文大标题 F_TITLE   = {F_TITLE}')
print(f'  中文正文   F_HEAD    = {F_HEAD}')
print(f'  数字       F_NUM     = {F_NUM}')
print(f'  英文加粗   F_EN_BOLD = {F_EN_BOLD}')
print(f'  英文标签   F_EN      = {F_EN}')
print('=====================')

# ============ 主题配色 ============
NAVY       = RGBColor(0x0B, 0x2A, 0x4A)
NAVY_DEEP  = RGBColor(0x07, 0x1C, 0x33)
GOLD       = RGBColor(0xC8, 0xA2, 0x5B)
GOLD_LIGHT = RGBColor(0xE4, 0xCF, 0x9C)
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
IVORY      = RGBColor(0xFA, 0xF8, 0xF3)
LIGHT_BG   = RGBColor(0xF4, 0xF6, 0xF9)
DARK_TEXT  = RGBColor(0x1F, 0x2A, 0x3A)
GRAY_TEXT  = RGBColor(0x6B, 0x7A, 0x8F)
LINE_GRAY  = RGBColor(0xE3, 0xE8, 0xEF)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

prs = Presentation()
prs.slide_width  = SLIDE_W
prs.slide_height = SLIDE_H
BLANK = prs.slide_layouts[6]


# ============ 底层工具 ============
def _set_run(run, text, size, color, bold=False, font=F_BODY, italic=False, spacing=None):
    run.text = text
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.italic = italic
    run.font.name = font
    rPr = run._r.get_or_add_rPr()
    ea = rPr.find(qn('a:ea'))
    if ea is None:
        ea = etree.SubElement(rPr, qn('a:ea'))
    ea.set('typeface', font)
    if spacing is not None:
        rPr.set('spc', str(int(spacing * 100)))
    return run


def add_rect(slide, left, top, width, height, color, line_color=None, line_w=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    if line_color is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line_color
        shape.line.width = line_w or Pt(1)
    shape.shadow.inherit = False
    return shape


def add_line_shape(slide, left, top, width, height, color, weight=1.0):
    from pptx.enum.shapes import MSO_CONNECTOR
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, left, top,
                                     Emu(int(left) + int(width)), Emu(int(top) + int(height)))
    ln.line.color.rgb = color
    ln.line.width = Pt(weight)
    ln.shadow.inherit = False
    return ln


def add_text(slide, left, top, width, height, text, size=14, color=DARK_TEXT,
             bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
             font=F_BODY, italic=False, spacing=None, line_spacing=None):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Emu(0)
    tf.margin_top = tf.margin_bottom = Emu(0)
    p = tf.paragraphs[0]
    p.alignment = align
    if line_spacing is not None:
        p.line_spacing = line_spacing
    _set_run(p.add_run(), text, size, color, bold, font, italic, spacing)
    return tb


def add_multi_text(slide, left, top, width, height, segments,
                   align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=None):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Emu(0)
    tf.margin_top = tf.margin_bottom = Emu(0)
    p = tf.paragraphs[0]
    p.alignment = align
    if line_spacing is not None:
        p.line_spacing = line_spacing
    for text, kw in segments:
        _set_run(p.add_run(), text, kw.get('size', 14), kw.get('color', DARK_TEXT),
                 kw.get('bold', False), kw.get('font', F_BODY),
                 kw.get('italic', False), kw.get('spacing'))
    return tb


def add_bullets(slide, left, top, width, height, items, size=14, color=DARK_TEXT,
                bullet_color=GOLD, spacing=Pt(8), line_spacing=1.3, font=F_BODY):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Emu(0)
    tf.margin_top = tf.margin_bottom = Emu(0)
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = spacing
        p.line_spacing = line_spacing
        _set_run(p.add_run(), '—  ', size, bullet_color, True, F_EN_BOLD)
        _set_run(p.add_run(), item, size, color, False, font)
    return tb


def page_header(slide, title_cn, title_en, idx, total=8):
    add_rect(slide, Inches(0.7), Inches(0.55), Inches(0.5), Inches(0.05), GOLD)
    add_text(slide, Inches(0.7), Inches(0.72), Inches(1), Inches(0.4),
             f'0{idx}', size=12, color=GOLD, bold=True, font=F_EN_BOLD, spacing=2)
    add_text(slide, Inches(1.15), Inches(0.72), Inches(4), Inches(0.4),
             title_en.upper(), size=11, color=GRAY_TEXT, font=F_EN, spacing=3)
    add_text(slide, Inches(0.7), Inches(1.1), Inches(12), Inches(0.7),
             title_cn, size=30, color=NAVY, bold=True, font=F_TITLE)
    add_line_shape(slide, Inches(0.7), Inches(1.85), Inches(11.9), Inches(0), LINE_GRAY, 0.75)
    add_rect(slide, 0, Inches(7.2), SLIDE_W, Inches(0.3), NAVY_DEEP)
    add_text(slide, Inches(0.7), Inches(7.23), Inches(8), Inches(0.25),
             '2026 外贸业务规划  ·  Foreign Trade Business Plan',
             size=9, color=GRAY_TEXT, font=F_EN, spacing=2)
    add_text(slide, Inches(11.3), Inches(7.23), Inches(1.3), Inches(0.25),
             f'{idx:02d} / {total:02d}', size=10, color=GOLD,
             bold=True, align=PP_ALIGN.RIGHT, font=F_EN_BOLD, spacing=2)


# ============ Slide 1: 封面 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, NAVY)
add_rect(s, Inches(10.8), 0, Inches(2.533), SLIDE_H, NAVY_DEEP)
add_rect(s, Inches(10.75), 0, Inches(0.05), SLIDE_H, GOLD)
add_rect(s, Inches(1.0), Inches(1.15), Inches(0.4), Inches(0.04), GOLD)
add_text(s, Inches(1.0), Inches(1.3), Inches(6), Inches(0.4),
         'BUSINESS PLAN  /  2026', size=12, color=GOLD,
         bold=True, font=F_EN_BOLD, spacing=4)
add_text(s, Inches(1.0), Inches(2.55), Inches(9.5), Inches(1.4),
         '外贸业务', size=68, color=WHITE, bold=True, font=F_TITLE)
add_multi_text(s, Inches(1.0), Inches(3.75), Inches(9.5), Inches(1.4),
               [('规划', {'size': 68, 'color': WHITE, 'bold': True, 'font': F_TITLE}),
                (' · 2026', {'size': 40, 'color': GOLD, 'bold': True, 'font': F_EN_BOLD})])
add_text(s, Inches(1.0), Inches(5.15), Inches(9), Inches(0.5),
         'Foreign Trade Business Plan',
         size=18, color=GOLD_LIGHT, font=F_EN, italic=True, spacing=2)
add_line_shape(s, Inches(1.0), Inches(6.1), Inches(4), Inches(0), GOLD, 1.2)
add_multi_text(s, Inches(1.0), Inches(6.25), Inches(9), Inches(0.4),
               [('汇报人 ', {'size': 11, 'color': GRAY_TEXT, 'font': F_EN, 'spacing': 2}),
                ('业务发展部', {'size': 12, 'color': WHITE, 'bold': True, 'font': F_HEAD}),
                ('    /    ', {'size': 11, 'color': GRAY_TEXT, 'font': F_EN}),
                ('DATE ', {'size': 11, 'color': GRAY_TEXT, 'font': F_EN, 'spacing': 2}),
                ('2026.06', {'size': 12, 'color': WHITE, 'bold': True, 'font': F_EN_BOLD})])
add_text(s, Inches(10.95), Inches(2.8), Inches(2.2), Inches(2),
         '26', size=140, color=GOLD, bold=True,
         font=F_NUM, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, Inches(10.95), Inches(4.8), Inches(2.2), Inches(0.4),
         'FISCAL YEAR', size=10, color=GRAY_TEXT,
         font=F_EN, align=PP_ALIGN.CENTER, spacing=4)


# ============ Slide 2: 目录 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, IVORY)
page_header(s, '目  录', 'CONTENTS', 2)
contents = [
    ('01', '行业概况', 'Global Trade Overview'),
    ('02', '市场分析', 'Market Analysis'),
    ('03', '产品策略', 'Product Strategy'),
    ('04', '渠道布局', 'Channel Layout'),
    ('05', '运营计划', 'Operations Plan'),
    ('06', '风险管控', 'Risk Management'),
]
col_w = Inches(5.9)
for i, (no, cn, en) in enumerate(contents):
    col = i % 2
    row = i // 2
    left = Inches(0.7) + col * (col_w + Inches(0.2))
    top  = Inches(2.15) + row * Inches(1.57)
    add_text(s, left, top, Inches(1.1), Inches(1.0),
             no, size=44, color=GOLD, bold=True,
             font=F_NUM, anchor=MSO_ANCHOR.MIDDLE)
    add_line_shape(s, left + Inches(1.15), top + Inches(0.1), Inches(0), Inches(0.9), LINE_GRAY, 1)
    add_text(s, left + Inches(1.4), top + Inches(0.18), col_w - Inches(1.4), Inches(0.5),
             cn, size=19, color=NAVY, bold=True, font=F_TITLE)
    add_text(s, left + Inches(1.4), top + Inches(0.68), col_w - Inches(1.4), Inches(0.35),
             en, size=11, color=GRAY_TEXT, font=F_EN, italic=True, spacing=2)


# ============ Slide 3: 行业概况 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
page_header(s, '行业概况', 'Global Trade Overview', 3)
stats = [
    ('32.0', 'T', '美元', '全球贸易总额', '+2.7% YoY', NAVY),
    ('5.8',  '%', '',    '跨境电商年增长率', '持续高速增长', GOLD),
    ('68',   '%', '',    'RCEP 区域贸易占比', '亚太为核心', RGBColor(0x27, 0x84, 0x4B)),
]
card_w = Inches(3.85)
card_h = Inches(2.6)
card_top = Inches(2.2)
for i, (num, unit, sub_unit, label, trend, color) in enumerate(stats):
    left = Inches(0.7) + i * (card_w + Inches(0.2))
    add_rect(s, left, card_top, card_w, card_h, LIGHT_BG)
    add_rect(s, left, card_top, Inches(0.06), card_h, color)
    add_multi_text(s, left + Inches(0.35), card_top + Inches(0.45), card_w - Inches(0.6), Inches(1.1),
                   [(num, {'size': 56, 'color': color, 'bold': True, 'font': F_NUM}),
                    (f' {unit}', {'size': 22, 'color': color, 'bold': True, 'font': F_EN_BOLD})],
                   anchor=MSO_ANCHOR.BOTTOM)
    if sub_unit:
        add_text(s, left + Inches(0.35), card_top + Inches(1.5), card_w - Inches(0.6), Inches(0.3),
                 sub_unit, size=10, color=GRAY_TEXT, font=F_EN, spacing=2)
    add_text(s, left + Inches(0.35), card_top + Inches(1.85), card_w - Inches(0.6), Inches(0.4),
             label, size=14, color=DARK_TEXT, bold=True, font=F_HEAD)
    add_text(s, left + Inches(0.35), card_top + Inches(2.25), card_w - Inches(0.6), Inches(0.3),
             trend, size=11, color=color, font=F_EN, italic=True, spacing=1)
add_text(s, Inches(0.7), Inches(5.15), Inches(12), Inches(0.4),
         '2026 外贸行业三大趋势', size=16, color=NAVY, bold=True, font=F_TITLE)
add_rect(s, Inches(0.7), Inches(5.6), Inches(0.3), Inches(0.04), GOLD)
add_bullets(s, Inches(0.7), Inches(5.8), Inches(12), Inches(1.4), [
    '数字化转型加速：B2B 平台与独立站成为获客主渠道，线上成交占比突破 40%',
    '区域化贸易深化：RCEP、CPTPP 等协定推动亚太区域内贸易便利化',
    '绿色贸易壁垒兴起：欧盟 CBAM 碳关税正式实施，ESG 合规成为准入门槛',
], size=13, line_spacing=1.35)


# ============ Slide 4: 市场分析 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
page_header(s, '市场分析', 'Market Analysis', 4)
add_text(s, Inches(0.7), Inches(2.15), Inches(6), Inches(0.4),
         '目标区域市场', size=17, color=NAVY, bold=True, font=F_TITLE)
add_text(s, Inches(0.7), Inches(2.55), Inches(6), Inches(0.3),
         'TARGET MARKETS', size=10, color=GOLD,
         bold=True, font=F_EN_BOLD, spacing=3)
markets = [
    ('东南亚', 5, '增长最快，RCEP 关税红利'),
    ('中东',   4, '基建需求旺盛，利润空间大'),
    ('拉美',   4, '电商渗透率快速提升'),
    ('欧盟',   3, '合规门槛高，客单价高'),
]
for i, (region, star, note) in enumerate(markets):
    top = Inches(3.05) + i * Inches(0.9)
    add_rect(s, Inches(0.7), top, Inches(0.06), Inches(0.75), GOLD)
    add_text(s, Inches(0.9), top + Inches(0.05), Inches(1.8), Inches(0.4),
             region, size=15, color=NAVY, bold=True, font=F_HEAD)
    add_multi_text(s, Inches(0.9), top + Inches(0.42), Inches(2.2), Inches(0.35),
                   [('★' * star, {'size': 11, 'color': GOLD, 'font': F_EN}),
                    (' ' + '☆' * (5 - star), {'size': 11, 'color': LINE_GRAY, 'font': F_EN})])
    add_text(s, Inches(3.1), top + Inches(0.15), Inches(3.5), Inches(0.5),
             note, size=12, color=GRAY_TEXT, font=F_BODY, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, Inches(7.6), Inches(2.15), Inches(5.5), Inches(0.4),
         '竞争格局 SWOT', size=17, color=NAVY, bold=True, font=F_TITLE)
add_text(s, Inches(7.6), Inches(2.55), Inches(5.5), Inches(0.3),
         'COMPETITIVE LANDSCAPE', size=10, color=GOLD,
         bold=True, font=F_EN_BOLD, spacing=3)
swot = [
    ('S', 'STRENGTHS',  '供应链成熟 · 成本控制强 · 响应快', NAVY),
    ('W', 'WEAKNESSES', '品牌溢价弱 · 海外仓布局滞后',     RGBColor(0xC0, 0x39, 0x2B)),
    ('O', 'OPPORTUNITIES', '跨境电商政策利好 · 新兴市场开放', RGBColor(0x27, 0x84, 0x4B)),
    ('T', 'THREATS',    '贸易摩擦 · 汇率波动 · 关税壁垒',   RGBColor(0xE0, 0x7B, 0x00)),
]
for i, (tag, en, desc, color) in enumerate(swot):
    top = Inches(3.05) + i * Inches(0.9)
    add_rect(s, Inches(7.6), top, Inches(0.7), Inches(0.75), color)
    add_text(s, Inches(7.6), top, Inches(0.7), Inches(0.75),
             tag, size=28, color=WHITE, bold=True,
             font=F_EN_BOLD, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, Inches(8.45), top + Inches(0.06), Inches(4.5), Inches(0.3),
             en, size=10, color=color, bold=True, font=F_EN_BOLD, spacing=2)
    add_text(s, Inches(8.45), top + Inches(0.36), Inches(4.5), Inches(0.4),
             desc, size=12, color=DARK_TEXT, font=F_BODY)


# ============ Slide 5: 产品策略 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, LIGHT_BG)
page_header(s, '产品策略', 'Product Strategy', 5)
products = [
    ('01', '核心产品', 'CORE',     '主力出货', '高性价比工业品\n规模化生产',     '55%', NAVY),
    ('02', '升级产品', 'UPGRADE',  '高附加值', '智能 / 定制化产品\n提升毛利空间', '25%', GOLD),
    ('03', '新品孵化', 'INCUBATE', '趋势品类', '新能源配件\n绿色环保产品',       '20%', RGBColor(0x27, 0x84, 0x4B)),
]
card_w = Inches(3.9)
card_h = Inches(4.3)
card_top = Inches(2.2)
for i, (no, cn, en, sub, desc, ratio, color) in enumerate(products):
    left = Inches(0.7) + i * (card_w + Inches(0.2))
    add_rect(s, left, card_top, card_w, card_h, WHITE)
    add_rect(s, left, card_top, card_w, Inches(1.1), color)
    add_text(s, left + Inches(0.3), card_top + Inches(0.18), Inches(1), Inches(0.5),
             no, size=24, color=GOLD_LIGHT, bold=True, font=F_NUM)
    add_text(s, left + Inches(0.3), card_top + Inches(0.62), card_w - Inches(0.6), Inches(0.4),
             cn, size=20, color=WHITE, bold=True, font=F_TITLE)
    add_text(s, left + card_w - Inches(1.3), card_top + Inches(0.25), Inches(1), Inches(0.3),
             en, size=9, color=GOLD_LIGHT, font=F_EN_BOLD, align=PP_ALIGN.RIGHT, spacing=2)
    add_text(s, left + Inches(0.3), card_top + Inches(1.3), card_w - Inches(0.6), Inches(0.35),
             sub, size=12, color=color, bold=True, font=F_HEAD)
    add_line_shape(s, left + Inches(0.3), card_top + Inches(1.7), Inches(0.6), Inches(0), GOLD, 1.5)
    add_text(s, left + Inches(0.3), card_top + Inches(1.95), card_w - Inches(0.6), Inches(1.2),
             desc, size=14, color=DARK_TEXT, font=F_BODY, line_spacing=1.4)
    add_rect(s, left + Inches(0.3), card_top + Inches(3.45), card_w - Inches(0.6), Inches(0.04), LINE_GRAY)
    add_text(s, left + Inches(0.3), card_top + Inches(3.55), Inches(2), Inches(0.5),
             '占比', size=11, color=GRAY_TEXT, font=F_EN, spacing=2, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, left + card_w - Inches(1.6), card_top + Inches(3.5), Inches(1.3), Inches(0.6),
             ratio, size=32, color=color, bold=True,
             font=F_NUM, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, Inches(0.7), Inches(6.75), Inches(12), Inches(0.35),
         '策略：稳定核心  ·  做强升级  ·  布局新品，形成可持续的产品矩阵',
         size=12, color=GRAY_TEXT, font=F_HEAD, align=PP_ALIGN.CENTER, italic=True)


# ============ Slide 6: 渠道布局 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
page_header(s, '渠道布局', 'Channel Layout', 6)
add_text(s, Inches(0.7), Inches(2.15), Inches(6), Inches(0.4),
         '销售渠道结构', size=17, color=NAVY, bold=True, font=F_TITLE)
add_text(s, Inches(0.7), Inches(2.55), Inches(6), Inches(0.3),
         'CHANNEL STRUCTURE', size=10, color=GOLD,
         bold=True, font=F_EN_BOLD, spacing=3)
channels = [
    ('B2B 平台',        35, NAVY,                     'Alibaba / 环球资源'),
    ('跨境电商',        28, GOLD,                     'Amazon / 独立站'),
    ('海外展会 / 直销', 22, RGBColor(0x27, 0x84, 0x4B), '广交会 / 法兰克福展'),
    ('传统代理商',      15, GRAY_TEXT,                 '区域经销网络'),
]
bar_top = Inches(3.1)
bar_left = Inches(0.7)
bar_total_w = Inches(11.95)
bar_h = Inches(0.65)
x_offset = 0
for name, pct, color, _ in channels:
    seg_w = Emu(int(bar_total_w * (pct / 100)))
    add_rect(s, Emu(int(bar_left) + x_offset), bar_top, seg_w, bar_h, color)
    if pct >= 12:
        add_text(s, Emu(int(bar_left) + x_offset), bar_top, seg_w, bar_h,
                 f'{pct}%', size=16, color=WHITE, bold=True,
                 font=F_EN_BOLD, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    x_offset += int(seg_w)
legend_top = Inches(3.95)
for i, (name, pct, color, sub) in enumerate(channels):
    left = Inches(0.7) + i * Inches(3.05)
    add_rect(s, left, legend_top, Inches(0.22), Inches(0.22), color)
    add_text(s, left + Inches(0.32), legend_top - Inches(0.05), Inches(2.7), Inches(0.3),
             name, size=12, color=DARK_TEXT, bold=True, font=F_HEAD)
    add_text(s, left + Inches(0.32), legend_top + Inches(0.2), Inches(2.7), Inches(0.3),
             sub, size=10, color=GRAY_TEXT, font=F_EN, italic=True, spacing=1)
add_text(s, Inches(0.7), Inches(4.75), Inches(12), Inches(0.4),
         '渠道建设重点举措', size=17, color=NAVY, bold=True, font=F_TITLE)
add_text(s, Inches(0.7), Inches(5.15), Inches(12), Inches(0.3),
         'KEY INITIATIVES', size=10, color=GOLD,
         bold=True, font=F_EN_BOLD, spacing=3)
actions = [
    ('01', '平台深耕',   '提升 Alibaba 金牌店铺运营，P4P 投放精细化'),
    ('02', '独立站建设', '搭建品牌官网 + Google Ads 引流，沉淀私域流量'),
    ('03', '展会回归',   '重点参加广交会、法兰克福展，开拓欧美直客'),
    ('04', '海外仓',     '美西 / 德国海外仓布局，实现 3 日达'),
]
for i, (no, title, desc) in enumerate(actions):
    col = i % 2
    row = i // 2
    left = Inches(0.7) + col * Inches(6.1)
    top  = Inches(5.6) + row * Inches(0.8)
    add_text(s, left, top, Inches(0.5), Inches(0.6),
             no, size=20, color=GOLD, bold=True, font=F_NUM, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, left + Inches(0.55), top, Inches(2), Inches(0.35),
             title, size=13, color=NAVY, bold=True, font=F_HEAD)
    add_text(s, left + Inches(0.55), top + Inches(0.33), Inches(5.2), Inches(0.35),
             desc, size=11, color=GRAY_TEXT, font=F_BODY)


# ============ Slide 7: 运营计划 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, LIGHT_BG)
page_header(s, '运营计划', 'Operations Plan', 7)
quarters = [
    ('Q1', 'JAN—MAR', '夯实基础', ['完成产品认证', '平台店铺升级', '团队扩编'],     NAVY),
    ('Q2', 'APR—JUN', '渠道拓展', ['独立站上线',   '海外仓落地',   '春季展会'],     GOLD),
    ('Q3', 'JUL—SEP', '放量增长', ['旺季备货',     '广告加投',     '新市场切入'],   RGBColor(0x27, 0x84, 0x4B)),
    ('Q4', 'OCT—DEC', '收官冲刺', ['黑五圣诞大促', '年度回款',     '次年规划'],     RGBColor(0xC0, 0x39, 0x2B)),
]
card_w = Inches(2.95)
card_h = Inches(4.5)
card_top = Inches(2.2)
for i, (q, months, theme, tasks, color) in enumerate(quarters):
    left = Inches(0.55) + i * (card_w + Inches(0.15))
    add_rect(s, left, card_top, card_w, card_h, WHITE)
    add_rect(s, left, card_top, card_w, Inches(1.25), color)
    add_text(s, left, card_top + Inches(0.18), card_w, Inches(0.6),
             q, size=34, color=WHITE, bold=True,
             font=F_EN_BOLD, align=PP_ALIGN.CENTER)
    add_text(s, left, card_top + Inches(0.78), card_w, Inches(0.3),
             months, size=10, color=GOLD_LIGHT,
             font=F_EN, align=PP_ALIGN.CENTER, spacing=3)
    add_text(s, left, card_top + Inches(1.4), card_w, Inches(0.4),
             theme, size=15, color=color, bold=True,
             font=F_TITLE, align=PP_ALIGN.CENTER)
    add_line_shape(s, left + Inches(1.1), card_top + Inches(1.9), Inches(0.75), Inches(0), GOLD, 1.5)
    for j, task in enumerate(tasks):
        top = card_top + Inches(2.15) + j * Inches(0.65)
        add_text(s, left + Inches(0.3), top, Inches(0.4), Inches(0.5),
                 f'{j+1:02d}', size=11, color=GOLD, bold=True,
                 font=F_NUM, anchor=MSO_ANCHOR.MIDDLE)
        add_text(s, left + Inches(0.75), top, card_w - Inches(1), Inches(0.5),
                 task, size=12, color=DARK_TEXT, font=F_BODY, anchor=MSO_ANCHOR.MIDDLE)
add_rect(s, Inches(0.55), Inches(6.85), Inches(12.25), Inches(0.32), NAVY)
add_multi_text(s, Inches(0.55), Inches(6.85), Inches(12.25), Inches(0.32),
               [('年度目标   ', {'size': 11, 'color': GRAY_TEXT, 'font': F_EN, 'spacing': 2}),
                ('营收增长 35%',  {'size': 12, 'color': GOLD, 'bold': True, 'font': F_HEAD}),
                ('   |   ', {'size': 11, 'color': GRAY_TEXT, 'font': F_EN}),
                ('新增客户 500+',  {'size': 12, 'color': GOLD, 'bold': True, 'font': F_HEAD}),
                ('   |   ', {'size': 11, 'color': GRAY_TEXT, 'font': F_EN}),
                ('跨境电商占比 40%', {'size': 12, 'color': GOLD, 'bold': True, 'font': F_HEAD})],
               align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


# ============ Slide 8: 风险管控 ============
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
page_header(s, '风险管控', 'Risk Management', 8)
risks = [
    ('01', '贸易政策风险', 'POLICY',     '关税调整 · 出口管制 · 制裁清单', '多元化市场布局 + 实时政策监控 + 法律顾问对接', RGBColor(0xC0, 0x39, 0x2B)),
    ('02', '汇率波动风险', 'EXCHANGE',   '汇率侵蚀利润 · 回款周期长',     '远期结售锁汇 + 多币种结算 + 缩短账期',         RGBColor(0xE0, 0x7B, 0x00)),
    ('03', '供应链风险',   'SUPPLY',     '原材料涨价 · 物流拥堵 · 产能不足', '多供应商备份 + 安全库存 + 多式联运',          RGBColor(0x27, 0x84, 0x4B)),
    ('04', '合规风险',     'COMPLIANCE', '产品认证 · 知识产权 · 数据隐私', '各国合规清单 + 专利排查 + GDPR/CBAM 专项应对', NAVY),
]
for i, (no, risk, en, impact, action, color) in enumerate(risks):
    col = i % 2
    row = i // 2
    left = Inches(0.7) + col * Inches(6.05)
    top  = Inches(2.2) + row * Inches(2.45)
    add_rect(s, left, top, Inches(5.85), Inches(2.25), LIGHT_BG)
    add_rect(s, left, top, Inches(0.1), Inches(2.25), color)
    add_text(s, left + Inches(0.3), top + Inches(0.18), Inches(0.8), Inches(0.4),
             no, size=18, color=color, bold=True, font=F_NUM)
    add_text(s, left + Inches(0.85), top + Inches(0.22), Inches(2), Inches(0.35),
             en, size=9, color=GRAY_TEXT, font=F_EN_BOLD, spacing=3, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, left + Inches(0.3), top + Inches(0.6), Inches(5.4), Inches(0.45),
             risk, size=18, color=color, bold=True, font=F_TITLE)
    add_text(s, left + Inches(0.3), top + Inches(1.15), Inches(0.8), Inches(0.3),
             '影响', size=10, color=GRAY_TEXT, font=F_EN, spacing=2)
    add_text(s, left + Inches(1.0), top + Inches(1.15), Inches(4.7), Inches(0.4),
             impact, size=11, color=DARK_TEXT, font=F_BODY)
    add_text(s, left + Inches(0.3), top + Inches(1.65), Inches(0.8), Inches(0.3),
             '应对', size=10, color=color, bold=True, font=F_EN, spacing=2)
    add_text(s, left + Inches(1.0), top + Inches(1.65), Inches(4.7), Inches(0.5),
             action, size=11, color=color, bold=True, font=F_HEAD)


# ============ 保存 ============
out = r'E:\Alacritty\外贸业务规划_v3.pptx'
prs.save(out)
print('saved:', out)
print('slides:', len(prs.slides._sldIdLst))
