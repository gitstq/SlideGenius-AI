<p align="center">
  <h1 align="center">🎨 SlideGenius-AI</h1>
  <p align="center">
    <strong>AI驱动的原生可编辑PPT生成引擎</strong><br>
    <em>AI-Powered Native Editable PPT Generation Engine</em>
  </p>
  <p align="center">
    <a href="#简体中文">简体中文</a> ·
    <a href="#繁體中文">繁體中文</a> ·
    <a href="#english">English</a>
  </p>
  <p align="center">
    <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python">
    <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
    <img src="https://img.shields.io/badge/Zero_Node.js-✓-success.svg" alt="Zero Node.js">
    <img src="https://img.shields.io/badge/Themes-8-purple.svg" alt="8 Themes">
  </p>
</p>

---

<a id="简体中文"></a>
## 🎉 项目介绍

**SlideGenius-AI** 是一款轻量级的AI驱动PPT生成引擎，能够从Markdown、纯文本或AI生成的主题内容中，快速创建**原生可编辑的PowerPoint文件**。

### 💡 解决的痛点

- ❌ 传统PPT生成工具输出的是图片，无法编辑 → ✅ 输出真正的OOXML元素，每个文字、形状都可编辑
- ❌ 在线工具依赖网络，数据不安全 → ✅ 纯本地运行，数据零泄露
- ❌ Node.js生态工具安装复杂 → ✅ 纯Python实现，零Node.js依赖
- ❌ 主题单一，缺乏设计感 → ✅ 内置8种专业主题，覆盖商务、学术、创意等场景

### 🌟 自研差异化亮点

- **零Node.js依赖**：纯Python实现，仅需`python-pptx`一个外部依赖
- **原生可编辑**：输出真正的文本框、形状、装饰条，非图片嵌入
- **多LLM后端**：支持OpenAI、DeepSeek、Ollama、Anthropic、智谱等
- **智能内容结构化**：自动解析Markdown为标题页、内容页、要点页、双栏页等
- **8种内置主题**：Modern Blue、Dark Professional、Nature Green等

---

<a id="简体中文-特性"></a>
## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📝 **Markdown导入** | 从Markdown文件一键生成PPT，自动识别标题层级、列表、引用 |
| 🤖 **AI内容生成** | 输入主题，AI自动生成结构化的演示文稿内容 |
| 🎨 **8种专业主题** | Modern、Dark、Nature、Elegant、Warm、Ocean、Minimal、Gradient |
| 📊 **多种幻灯片类型** | 标题页、章节分隔页、内容页、要点列表页、双栏布局页、结尾页 |
| 🔧 **零Node.js依赖** | 纯Python实现，安装简单，跨平台兼容 |
| 🌐 **多LLM支持** | OpenAI、DeepSeek、Ollama、Anthropic、智谱GLM |
| ⚙️ **灵活配置** | 支持配置文件和环境变量，适配不同使用场景 |
| 📦 **单文件输出** | 生成标准.pptx文件，可直接用PowerPoint/WPS打开编辑 |

---

<a id="简体中文-快速开始"></a>
## 🚀 快速开始

### 环境要求

- **Python** >= 3.8
- **pip** (Python包管理器)

### 安装

```bash
# 从PyPI安装（推荐）
pip install slidegenius-ai

# 或从源码安装
git clone https://github.com/gitstq/SlideGenius-AI.git
cd SlideGenius-AI
pip install -e .
```

### 基本使用

```bash
# 从Markdown文件生成PPT
slidegenius from-markdown slides.md -o presentation.pptx

# 指定主题
slidegenius from-markdown slides.md -o presentation.pptx -t dark

# 从纯文本生成PPT
slidegenius from-text "你的文本内容" --title "演示标题" -o output.pptx

# 从主题通过AI生成PPT（需要API Key）
export SLIDEGENIUS_API_KEY=your_api_key
slidegenius from-topic "AI技术趋势2025" --slides 12 -o ai_trends.pptx

# 从大纲通过AI生成PPT
slidegenius from-outline "1. 引言\n2. 方法\n3. 结果\n4. 结论" -o paper.pptx

# 查看所有可用主题
slidegenius themes

# 初始化配置文件
slidegenius init
```

---

<a id="简体中文-使用指南"></a>
## 📖 详细使用指南

### 1. Markdown格式规范

```markdown
# 演示文稿标题

## 第一部分：引言
- 要点一
- 要点二
- 要点三

## 第二部分：核心内容
正文内容会自动排版为内容页。

## 第三部分：总结
- 关键结论一
- 关键结论二
```

**格式说明：**
- `# 一级标题` → 演示文稿标题（第一张）或章节分隔页
- `## 二级标题` → 幻灯片标题
- `### 三级标题` → 幻灯片副标题
- `- 无序列表` → 要点列表
- `1. 有序列表` → 编号要点
- `> 引用` → 演讲者备注
- `---` → 分隔符

### 2. AI生成模式

AI模式需要配置LLM API Key：

```bash
# OpenAI
export SLIDEGENIUS_API_KEY=sk-xxx
export SLIDEGENIUS_LLM_PROVIDER=openai

# DeepSeek
export SLIDEGENIUS_API_KEY=sk-xxx
export SLIDEGENIUS_LLM_PROVIDER=deepseek

# Ollama（本地，无需API Key）
export SLIDEGENIUS_LLM_PROVIDER=ollama
export SLIDEGENIUS_BASE_URL=http://localhost:11434/v1
```

### 3. 主题一览

| 主题 | 适用场景 |
|------|----------|
| 📘 `modern` | 科技、商业演示（默认） |
| 🌙 `dark` | 高端演示、夜间场景 |
| 🌿 `nature` | 环保、健康、教育 |
| 💜 `elegant` | 创意、设计、艺术 |
| 🌅 `warm` | 旅游、美食、生活方式 |
| 🌊 `ocean` | 数据、科技、金融 |
| ⬜ `minimal` | 学术、报告、正式场合 |
| 🎨 `gradient` | 创意、营销、产品发布 |

### 4. 配置文件

```bash
slidegenius init  # 生成 slidegenius.json
```

编辑 `slidegenius.json` 自定义设置：

```json
{
  "llm": {
    "provider": "openai",
    "model": "gpt-4o-mini",
    "temperature": 0.7,
    "max_tokens": 4096
  },
  "slide": {
    "theme": "modern",
    "font_family": "Microsoft YaHei",
    "font_size_title": 36,
    "max_bullet_points": 6,
    "include_page_numbers": true
  }
}
```

---

<a id="简体中文-设计思路"></a>
## 💡 设计思路与迭代规划

### 设计理念

- **原生可编辑优先**：所有输出元素都是PowerPoint原生对象，而非图片
- **零外部依赖**：除python-pptx外无其他运行时依赖
- **AI辅助而非AI依赖**：支持纯本地模式（Markdown/文本），AI为可选增强
- **配置驱动**：通过配置文件和环境变量灵活控制

### 技术选型

| 组件 | 选择 | 原因 |
|------|------|------|
| 核心语言 | Python 3.8+ | 生态成熟，跨平台，开发者友好 |
| PPTX生成 | python-pptx | 最成熟的Python PPTX库 |
| LLM调用 | urllib (stdlib) | 零依赖HTTP调用 |
| CLI框架 | argparse | 标准库，无额外依赖 |

### 后续迭代计划

- [ ] 🎯 支持从URL/网页内容生成PPT
- [ ] 📊 支持图表（柱状图、饼图、折线图）
- [ ] 🖼️ 支持图片插入与智能布局
- [ ] 🎬 支持幻灯片动画与过渡效果
- [ ] 📐 支持自定义主题导入
- [ ] 🌐 支持更多语言的内容生成
- [ ] 🔄 支持PPTX模板继承

---

<a id="简体中文-打包部署"></a>
## 📦 打包与部署指南

### 作为Python包使用

```bash
pip install slidegenius-ai
```

### 作为独立脚本使用

```bash
git clone https://github.com/gitstq/SlideGenius-AI.git
cd SlideGenius-AI
pip install python-pptx
python -m slidegenius.cli from-markdown examples/sample.md -o output.pptx
```

### 兼容环境

| 环境 | 版本 |
|------|------|
| Python | 3.8, 3.9, 3.10, 3.11, 3.12 |
| 操作系统 | Windows, macOS, Linux |
| PowerPoint | 2016+, WPS Office, LibreOffice Impress |

---

<a id="简体中文-贡献指南"></a>
## 🤝 贡献指南

欢迎贡献代码！请遵循以下规范：

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feature/amazing-feature`
3. 提交更改：`git commit -m 'feat: add amazing feature'`
4. 推送分支：`git push origin feature/amazing-feature`
5. 提交 **Pull Request**

### 提交规范

| 前缀 | 用途 |
|------|------|
| `feat:` | 新增功能 |
| `fix:` | 修复问题 |
| `docs:` | 文档更新 |
| `refactor:` | 代码重构 |
| `test:` | 测试相关 |
| `chore:` | 构建/工具变更 |

---

<a id="简体中文-协议"></a>
## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

---

<a id="繁體中文"></a>
## 🎉 專案介紹

**SlideGenius-AI** 是一款輕量級的AI驅動PPT生成引擎，能夠從Markdown、純文字或AI生成的主題內容中，快速建立**原生可編輯的PowerPoint檔案**。

### 💡 解決的痛點

- ❌ 傳統PPT生成工具輸出的是圖片，無法編輯 → ✅ 輸出真正的OOXML元素，每個文字、形狀都可編輯
- ❌ 線上工具依賴網路，資料不安全 → ✅ 純本地執行，資料零洩漏
- ❌ Node.js生態工具安裝複雜 → ✅ 純Python實作，零Node.js依賴
- ❌ 主題單一，缺乏設計感 → ✅ 內建8種專業主題，涵蓋商務、學術、創意等場景

### 🌟 自研差異化亮點

- **零Node.js依賴**：純Python實作，僅需`python-pptx`一個外部依賴
- **原生可編輯**：輸出真正的文字框、形狀、裝飾條，非圖片嵌入
- **多LLM後端**：支援OpenAI、DeepSeek、Ollama、Anthropic、智譜等
- **智慧內容結構化**：自動解析Markdown為標題頁、內容頁、要點頁、雙欄頁等
- **8種內建主題**：Modern Blue、Dark Professional、Nature Green等

---

<a id="繁體中文-特性"></a>
## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📝 **Markdown匯入** | 從Markdown檔案一鍵生成PPT，自動識別標題層級、列表、引用 |
| 🤖 **AI內容生成** | 輸入主題，AI自動生成結構化的簡報內容 |
| 🎨 **8種專業主題** | Modern、Dark、Nature、Elegant、Warm、Ocean、Minimal、Gradient |
| 📊 **多種幻燈片類型** | 標題頁、章節分隔頁、內容頁、要點列表頁、雙欄佈局頁、結尾頁 |
| 🔧 **零Node.js依賴** | 純Python實作，安裝簡單，跨平台相容 |
| 🌐 **多LLM支援** | OpenAI、DeepSeek、Ollama、Anthropic、智譜GLM |
| ⚙️ **靈活配置** | 支援設定檔和環境變數，適配不同使用場景 |
| 📦 **單檔案輸出** | 生成標準.pptx檔案，可直接用PowerPoint/WPS開啟編輯 |

---

<a id="繁體中文-快速開始"></a>
## 🚀 快速開始

### 環境需求

- **Python** >= 3.8
- **pip**（Python套件管理器）

### 安裝

```bash
# 從PyPI安裝（推薦）
pip install slidegenius-ai

# 或從原始碼安裝
git clone https://github.com/gitstq/SlideGenius-AI.git
cd SlideGenius-AI
pip install -e .
```

### 基本使用

```bash
# 從Markdown檔案生成PPT
slidegenius from-markdown slides.md -o presentation.pptx

# 指定主題
slidegenius from-markdown slides.md -o presentation.pptx -t dark

# 從純文字生成PPT
slidegenius from-text "你的文字內容" --title "簡報標題" -o output.pptx

# 從主題透過AI生成PPT（需要API Key）
export SLIDEGENIUS_API_KEY=your_api_key
slidegenius from-topic "AI技術趨勢2025" --slides 12 -o ai_trends.pptx

# 從大綱透過AI生成PPT
slidegenius from-outline "1. 引言\n2. 方法\n3. 結果\n4. 結論" -o paper.pptx

# 查看所有可用主題
slidegenius themes

# 初始化設定檔
slidegenius init
```

---

<a id="繁體中文-使用指南"></a>
## 📖 詳細使用指南

### 1. Markdown格式規範

```markdown
# 簡報標題

## 第一部分：引言
- 要點一
- 要點二
- 要點三

## 第二部分：核心內容
正文內容會自動排版為內容頁。

## 第三部分：總結
- 關鍵結論一
- 關鍵結論二
```

### 2. AI生成模式

```bash
# OpenAI
export SLIDEGENIUS_API_KEY=sk-xxx
export SLIDEGENIUS_LLM_PROVIDER=openai

# DeepSeek
export SLIDEGENIUS_API_KEY=sk-xxx
export SLIDEGENIUS_LLM_PROVIDER=deepseek

# Ollama（本地，無需API Key）
export SLIDEGENIUS_LLM_PROVIDER=ollama
```

### 3. 主題一覽

| 主題 | 適用場景 |
|------|----------|
| 📘 `modern` | 科技、商務簡報（預設） |
| 🌙 `dark` | 高端簡報、夜間場景 |
| 🌿 `nature` | 環保、健康、教育 |
| 💜 `elegant` | 創意、設計、藝術 |
| 🌅 `warm` | 旅遊、美食、生活方式 |
| 🌊 `ocean` | 資料、科技、金融 |
| ⬜ `minimal` | 學術、報告、正式場合 |
| 🎨 `gradient` | 創意、行銷、產品發布 |

---

<a id="繁體中文-設計思路"></a>
## 💡 設計思路與迭代規劃

### 設計理念

- **原生可編輯優先**：所有輸出元素都是PowerPoint原生物件，而非圖片
- **零外部依賴**：除python-pptx外無其他執行期依賴
- **AI輔助而非AI依賴**：支援純本地模式（Markdown/文字），AI為可選增強
- **配置驅動**：透過設定檔和環境變數靈活控制

### 後續迭代計劃

- [ ] 🎯 支援從URL/網頁內容生成PPT
- [ ] 📊 支援圖表（柱狀圖、圓餅圖、折線圖）
- [ ] 🖼️ 支援圖片插入與智慧佈局
- [ ] 🎬 支援幻燈片動畫與過渡效果
- [ ] 📐 支援自訂主題匯入

---

<a id="繁體中文-貢獻指南"></a>
## 🤝 貢獻指南

歡迎貢獻程式碼！請遵循以下規範：

1. **Fork** 本儲存庫
2. 建立特性分支：`git checkout -b feature/amazing-feature`
3. 提交變更：`git commit -m 'feat: add amazing feature'`
4. 推送分支：`git push origin feature/amazing-feature`
5. 提交 **Pull Request**

---

<a id="繁體中文-協議"></a>
## 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

---

<a id="english"></a>
## 🎉 Introduction

**SlideGenius-AI** is a lightweight AI-powered PPT generation engine that quickly creates **natively editable PowerPoint files** from Markdown, plain text, or AI-generated topic content.

### 💡 Problems Solved

- ❌ Traditional PPT generators output images that can't be edited → ✅ Outputs real OOXML elements — every text box and shape is editable
- ❌ Online tools require internet and compromise data privacy → ✅ Runs entirely locally, zero data leakage
- ❌ Node.js ecosystem tools are complex to install → ✅ Pure Python implementation, zero Node.js dependency
- ❌ Limited themes with poor design → ✅ 8 built-in professional themes for business, academic, and creative scenarios

### 🌟 Key Differentiators

- **Zero Node.js Dependency**: Pure Python, only requires `python-pptx` as external dependency
- **Natively Editable**: Outputs real text boxes, shapes, and decorative bars — not embedded images
- **Multi-LLM Backend**: Supports OpenAI, DeepSeek, Ollama, Anthropic, Zhipu GLM
- **Smart Content Structuring**: Auto-parses Markdown into title slides, content slides, bullet slides, two-column layouts
- **8 Built-in Themes**: Modern Blue, Dark Professional, Nature Green, and more

---

<a id="english-features"></a>
## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 📝 **Markdown Import** | One-click PPT generation from Markdown with auto-detection of headings, lists, quotes |
| 🤖 **AI Content Generation** | Enter a topic and let AI generate structured presentation content |
| 🎨 **8 Professional Themes** | Modern, Dark, Nature, Elegant, Warm, Ocean, Minimal, Gradient |
| 📊 **Multiple Slide Types** | Title, section divider, content, bullet list, two-column layout, ending slides |
| 🔧 **Zero Node.js Dependency** | Pure Python, simple installation, cross-platform compatible |
| 🌐 **Multi-LLM Support** | OpenAI, DeepSeek, Ollama, Anthropic, Zhipu GLM |
| ⚙️ **Flexible Configuration** | Config file and environment variable support |
| 📦 **Single File Output** | Standard .pptx files, editable in PowerPoint/WPS/LibreOffice |

---

<a id="english-quickstart"></a>
## 🚀 Quick Start

### Requirements

- **Python** >= 3.8
- **pip** package manager

### Installation

```bash
# Install from PyPI (recommended)
pip install slidegenius-ai

# Or install from source
git clone https://github.com/gitstq/SlideGenius-AI.git
cd SlideGenius-AI
pip install -e .
```

### Basic Usage

```bash
# Generate PPT from Markdown file
slidegenius from-markdown slides.md -o presentation.pptx

# Specify a theme
slidegenius from-markdown slides.md -o presentation.pptx -t dark

# Generate PPT from plain text
slidegenius from-text "Your text content" --title "Presentation Title" -o output.pptx

# Generate PPT from topic using AI (requires API key)
export SLIDEGENIUS_API_KEY=your_api_key
slidegenius from-topic "AI Technology Trends 2025" --slides 12 -o ai_trends.pptx

# Generate PPT from outline using AI
slidegenius from-outline "1. Introduction\n2. Methods\n3. Results\n4. Conclusion" -o paper.pptx

# List all available themes
slidegenius themes

# Initialize configuration file
slidegenius init
```

---

<a id="english-guide"></a>
## 📖 Detailed Guide

### 1. Markdown Format

```markdown
# Presentation Title

## Part 1: Introduction
- Point one
- Point two
- Point three

## Part 2: Core Content
Body text is automatically laid out as a content slide.

## Part 3: Summary
- Key conclusion one
- Key conclusion two
```

### 2. AI Generation Mode

```bash
# OpenAI
export SLIDEGENIUS_API_KEY=sk-xxx
export SLIDEGENIUS_LLM_PROVIDER=openai

# DeepSeek
export SLIDEGENIUS_API_KEY=sk-xxx
export SLIDEGENIUS_LLM_PROVIDER=deepseek

# Ollama (local, no API key needed)
export SLIDEGENIUS_LLM_PROVIDER=ollama
export SLIDEGENIUS_BASE_URL=http://localhost:11434/v1
```

### 3. Theme Gallery

| Theme | Best For |
|-------|----------|
| 📘 `modern` | Tech, business presentations (default) |
| 🌙 `dark` | Premium presentations, dark scenarios |
| 🌿 `nature` | Environmental, health, education |
| 💜 `elegant` | Creative, design, art |
| 🌅 `warm` | Travel, food, lifestyle |
| 🌊 `ocean` | Data, tech, finance |
| ⬜ `minimal` | Academic, reports, formal occasions |
| 🎨 `gradient` | Creative, marketing, product launches |

---

<a id="english-design"></a>
## 💡 Design Philosophy & Roadmap

### Design Principles

- **Native Editability First**: All output elements are native PowerPoint objects, not images
- **Zero External Dependencies**: Only `python-pptx` as runtime dependency
- **AI-Augmented, Not AI-Dependent**: Full local mode (Markdown/text), AI as optional enhancement
- **Configuration-Driven**: Flexible control via config files and environment variables

### Roadmap

- [ ] 🎯 URL/webpage content to PPT generation
- [ ] 📊 Chart support (bar, pie, line charts)
- [ ] 🖼️ Image insertion and smart layout
- [ ] 🎬 Slide animations and transitions
- [ ] 📐 Custom theme import
- [ ] 🌐 More language support for content generation
- [ ] 🔄 PPTX template inheritance

---

<a id="english-packaging"></a>
## 📦 Packaging & Deployment

### As a Python Package

```bash
pip install slidegenius-ai
```

### As a Standalone Script

```bash
git clone https://github.com/gitstq/SlideGenius-AI.git
cd SlideGenius-AI
pip install python-pptx
python -m slidegenius.cli from-markdown examples/sample.md -o output.pptx
```

### Compatible Environments

| Environment | Version |
|-------------|---------|
| Python | 3.8, 3.9, 3.10, 3.11, 3.12 |
| OS | Windows, macOS, Linux |
| PowerPoint | 2016+, WPS Office, LibreOffice Impress |

---

<a id="english-contributing"></a>
## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'feat: add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Submit a **Pull Request**

### Commit Convention

| Prefix | Purpose |
|--------|---------|
| `feat:` | New feature |
| `fix:` | Bug fix |
| `docs:` | Documentation update |
| `refactor:` | Code refactoring |
| `test:` | Test related |
| `chore:` | Build/tooling changes |

---

<a id="english-license"></a>
## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>
