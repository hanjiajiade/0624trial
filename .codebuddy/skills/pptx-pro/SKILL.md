---
name: pptx-pro
description: 专业 PPT 制作——创建、读取、编辑 .pptx 文件。含配色方案库、字体配对、版式设计原则、QA 流程。比 ppt skill 更注重设计工艺（project)
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, WebFetch
---

# PPTX Pro

专业 PPT 制作 skill，源自 Anthropic 官方 `pptx` skill，结合本项目的 `font_check.py` 字体自动检查。比 `ppt` skill 更注重设计工艺与 QA。

## 适用场景
- 创建幻灯片、路演 deck、演示文稿
- 读取/解析/提取 .pptx 内容
- 编辑现有 PPT

## 读取现有 PPT
```bash
python -m markitdown presentation.pptx          # 提取文本
# 或用 python-pptx 读取
python -c "from pptx import Presentation; p=Presentation('x.pptx'); [print(s.shapes.title.text) for sl in p.slides for s in [sl]]"
```

## 从零创建

### 工具选择
- **本机有 Python**：优先用 `python-pptx`（参考 `E:\Alacritty\make_ppt_v3.py`）
- **需要 Node**：可用 `pptxgenjs`（`npm install -g pptxgenjs`）

### 字体检查（必做）
```python
from font_check import FontResolver
fr = FontResolver()
F_TITLE = fr.pick('思源宋体', '方正粗雅宋', '华文中宋', '宋体')
F_HEAD  = fr.pick('微软雅黑', 'Microsoft YaHei', '等线', 'DengXian')
F_NUM   = fr.pick('Impact', 'Arial Black', 'Bahnschrift')
```

## 配色方案库（按主题选，不要默认蓝色）

| 主题 | 主色 | 辅色 | 强调色 |
|------|------|------|--------|
| 午夜高管 | `1E2761` 海军 | `CADCFC` 冰蓝 | `FFFFFF` 白 |
| 森林苔藓 | `2C5F2D` 森林 | `97BC62` 苔藓 | `F5F5F5` 奶油 |
| 珊瑚活力 | `F96167` 珊瑚 | `F9E795` 金 | `2F3C7E` 海军 |
| 暖陶土 | `B85042` 陶土 | `E7E8D1` 沙色 | `A7BEAE` 鼠尾草 |
| 海洋渐变 | `065A82` 深蓝 | `1C7293` 青蓝 | `21295C` 午夜 |
| 炭灰极简 | `36454F` 炭灰 | `F2F2F2` 灰白 | `212121` 黑 |
| 青色信任 | `028090` 青 | `00A896` 海泡 | `02C39A` 薄荷 |
| 浆果奶油 | `6D2E46` 浆果 | `A26769` 暗玫瑰 | `ECE2D0` 奶油 |
| 鼠尾草宁静 | `84B59F` 鼠尾草 | `69A297` 桉树 | `50808E` 石板 |
| 樱桃大胆 | `990011` 樱桃 | `FCF6F5` 灰白 | `2F3C7E` 海军 |

**配色原则**：
- 主导色占 60-70% 视觉权重，1-2 个辅色，一个锐利强调色
- 永远不要让所有颜色等权
- 深色背景用于标题+结尾页，浅色用于内容页（"三明治"结构）；或全程深色走高端感

## 字体配对

| 标题字体 | 正文字体 |
|---------|---------|
| Georgia | Calibri |
| Arial Black | Arial |
| Cambria | Calibri |
| Trebuchet MS | Calibri |
| Impact | Arial |
| Palatino | Garamond |
| Consolas | Calibri |

**字号**：
- 幻灯片标题 36-44pt 加粗
- 分节标题 20-24pt 加粗
- 正文 14-16pt
- 说明 10-12pt 弱化

## 版式原则

### 每页都要有视觉元素
图片、图表、图标、形状——纯文字页是可遗忘的。

**布局选项**：
- 两栏（左文右图）
- 图标+文字行（彩色圆圈里的图标 + 加粗标题 + 描述）
- 2×2 或 2×3 网格
- 半出血图片 + 内容叠加

**数据展示**：
- 大号统计数字（60-72pt 数字 + 小标签）
- 对比栏（前/后、优/缺）
- 时间轴或流程（编号步骤 + 箭头）

**间距**：
- 最小 0.5 英寸边距
- 内容块之间 0.3-0.5 英寸
- 留呼吸感，不要填满每一寸

### 避免（常见错误）
- 不要重复同一布局——跨页变化卡片、callout
- 不要居中正文——段落和列表左对齐，只标题居中
- 不要吝啬字号对比——标题 36pt+ 才能从 14-16pt 正文中跳出
- 不要默认蓝色——选反映具体主题的颜色
- **永远不要在标题下加强调线**——这是 AI 生成幻灯片的标志；用留白或背景色代替
- 不要只精修一页而其他页朴素——要么全做要么全简

## QA 流程（必做）

### 内容 QA
```bash
python -m markitdown output.pptx
python -m markitdown output.pptx | grep -iE "xxxx|lorem|ipsum|this.*(page|slide).*layout"
```
有 grep 结果说明有占位符残留，必须修。

### 视觉 QA
转图片检查：
```bash
# 需要 LibreOffice + poppler
soffice --headless --convert-to pdf output.pptx
pdftoppm -jpeg -r 150 output.pdf slide
```
生成 `slide-01.jpg` 等图片，逐页检查：
- 元素重叠（文字穿过形状、线条穿过文字）
- 文字溢出/被截断
- 装饰线为单行标题设计但标题换行了
- 页脚与上方内容碰撞
- 元素间距 < 0.3 英寸或卡片几乎相触
- 间距不均（一处空一处挤）
- 距边缘 < 0.5 英寸
- 栏对齐不一致
- 低对比度文字/图标

### 验证循环
1. 生成 → 转图 → 检查
2. 列出问题（没找到就再挑剔一点）
3. 修复
4. 重新验证受影响页——一个修复常引入新问题
5. 重复直到完整一遍无新问题

**至少完成一轮修复-验证循环，才能宣告完成。**

## 依赖
- `pip install "markitdown[pptx]"` —— 文本提取
- `pip install python-pptx` —— 创建/编辑
- `npm install -g pptxgenjs` —— Node 方案创建
- LibreOffice (`soffice`) —— PDF 转换
- Poppler (`pdftoppm`) —— PDF 转图片

## 本项目资源
- `E:\Alacritty\font_check.py` —— 字体自动检查
- `E:\Alacritty\make_ppt_v3.py` —— 参考实现

## 上游
- https://github.com/anthropics/skills/tree/main/skills/pptx
