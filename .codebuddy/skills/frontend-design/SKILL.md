---
name: frontend-design
description: 创建有设计感、生产级的前端界面——网站、落地页、仪表盘、React 组件。强调明确的美学方向、排版、布局与可用的 HTML/CSS/JS 代码（project)
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, WebFetch
---

# Frontend Design

创建生产级前端界面，目标不是"美化"，而是交付有设计观点、有工艺感的可用前端代码。源自 Anthropic 官方 `frontend-design` skill。

## 适用场景
- 网站、落地页、仪表盘
- 应用界面、React/Vue/Svelte 组件
- 现有 UI 重新设计

## 工作流程

### 1. 理解需求再选风格
- 识别受众、核心任务、领域、情感基调
- 技术约束：框架、现有样式、可访问性、响应式、导出目标
- 若仓库已有 design tokens / DESIGN.md，作为唯一事实来源

### 2. 锁定一个具体美学方向
不要"做得好看"，要选一个精确方向：
- 极简主义（brutally minimal）
- 编辑风（editorial）
- 奢华感（luxury）
- 趣味（playful）
- 工业风（industrial）
- 复古未来（retro-futuristic）
- 密集操作型（dense operational）
- 沉稳企业（calm enterprise）
- 艺术消费（artful consumer）

通过排版、间距、配色、层级、动效、组件形状让方向落地。

**避免通用 AI 默认**：紫蓝渐变、模糊玻璃卡片、可互换的 SaaS 布局、过度圆角卡片、stock 图标行、无意义装饰 blob。

### 3. 设计真实界面，不是占位海报
- 包含真实控件、空/加载/错误状态、表格、筛选、导航、响应式行为
- 用诚实内容。数据未知时标注"示例/待定"，不要编造

### 4. 生产级代码
- 优先用仓库现有框架、组件约定、图标、tokens、样式方案
- 独立产物用自包含 HTML/CSS/JS（除非用户要框架）
- 语义化标签、键盘可访问、可见焦点、合理对比度、响应式
- 用 CSS 变量管理重复的颜色/间距/阴影/字号

### 5. 精修视觉工艺
- **排版**：选有表现力但可读的字体配对。不要把默认系统字体当主视觉（除非方向就是功利主义）
- **配色**：角色清晰、克制使用强调色
- **布局**：对齐、节奏、密度、留白都要有意图
- **动效**：状态变化、揭示、反馈加目的性过渡，优先 transform + opacity
- **细节**：纹理、边框、阴影、分隔线、图标只在服务概念时使用

### 6. 交付前自检
- 移动端和桌面端都可用
- 文字不溢出容器
- 交互元素有 hover/focus/active/disabled 状态
- 避免明显的 AI 生成视觉套路
- 结果有一个"用户关掉页面后还能描述的难忘特质"

## 字体配对建议

| 标题字体 | 正文字体 | 气质 |
|---------|---------|------|
| Georgia | Calibri | 经典编辑 |
| Arial Black | Arial | 强力现代 |
| Cambria | Calibri | 商务正式 |
| Impact | Arial | 冲击力 |
| Palatino | Garamond | 文艺优雅 |
| Consolas | Calibri | 技术感 |

## 输出位置
直接写 `.html` / `.tsx` / `.vue` 文件到 `E:\Alacritty\` 或子目录。

## 上游
- https://github.com/anthropics/skills/tree/main/skills/frontend-design
