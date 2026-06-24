---
name: html-artifacts
description: 用 React + Tailwind + shadcn/ui 构建复杂的多组件 HTML 产物，最终打包成单文件 HTML。适用于需要状态管理、路由、多组件交互的 Web 应用、仪表盘、落地页（project)
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
---

# HTML Artifacts Builder

构建复杂的多组件 HTML 产物。源自 Anthropic 官方 `web-artifacts-builder` skill，本地化适配。

## 适用场景
- 需要 React 组件状态/路由交互的 Web 应用
- 仪表盘、后台管理界面
- 多组件落地页
- 需要打包成单文件 HTML 分享的产物

**不适用**：简单单文件 HTML/JSX（直接写 .html 即可）

## 技术栈
React 18 + TypeScript + Vite + Parcel（打包）+ Tailwind CSS 3.4 + shadcn/ui

## 工作流程

### 1. 初始化项目
```bash
cd E:\Alacritty
npm create vite@latest <project-name> -- --template react-ts
cd <project-name>
npm install
npm install -D tailwindcss@3.4.1 postcss autoprefixer
npx tailwindcss init -p
npm install shadcn-ui
```

配置 Tailwind：
```js
// tailwind.config.js
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: { extend: {} },
  plugins: [],
}
```

### 2. 开发
编辑 `src/` 下组件，遵循：
- 用 `@/` 路径别名（配置 `tsconfig.json` + `vite.config.ts`）
- shadcn/ui 组件按需引入
- 避免过度居中布局、紫蓝渐变、统一圆角（避免 AI slop）

### 3. 打包成单文件 HTML
```bash
npm install -D parcel @parcel/config-default parcel-resolver-tspaths html-inline
npx parcel build index.html --no-source-maps
# 或用 html-inline 把所有资源内联到一个 HTML
npx html-inline dist/index.html bundle.html
```

最终输出 `bundle.html`，可直接双击打开或分享。

## 设计原则（避免 AI slop）
- 不要过度居中布局
- 不要紫蓝渐变
- 不要统一圆角
- 不要 Inter 字体当主视觉
- 用 CSS 变量管理颜色/间距/阴影

## 输出位置
项目目录：`E:\Alacritty\<project-name>\`
最终产物：`E:\Alacritty\<project-name>\bundle.html`

## 参考资源
- shadcn/ui 组件文档：https://ui.shadcn.com/docs/components
- 上游：https://github.com/anthropics/skills/tree/main/skills/web-artifacts-builder
