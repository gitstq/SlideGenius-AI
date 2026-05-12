#!/usr/bin/env python3
"""
SlideGenius-AI CLI - 主命令行入口
AI驱动的原生可编辑PPT生成引擎

Usage:
    slidegenius from-markdown <input.md> -o output.pptx
    slidegenius from-text "topic or text" -o output.pptx
    slidegenius from-topic "AI Technology Trends" --slides 12 -o output.pptx
    slidegenius from-outline "outline text" -o output.pptx
    slidegenius themes
    slidegenius init
"""

import argparse
import sys
import os

# 确保可以导入包
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from slidegenius import __version__
from slidegenius.core.config import AppConfig, SUPPORTED_PROVIDERS
from slidegenius.core.parser import MarkdownParser, TextStructurer
from slidegenius.core.renderer import PPTXRenderer
from slidegenius.engines.llm_engine import LLMEngine
from slidegenius.themes.manager import ThemeManager


def cmd_from_markdown(args):
    """从Markdown文件生成PPT"""
    if not os.path.exists(args.input):
        print(f"❌ Error: File not found: {args.input}")
        sys.exit(1)

    with open(args.input, "r", encoding="utf-8") as f:
        markdown_text = f.read()

    config = AppConfig.load(args.config)
    theme_mgr = ThemeManager()
    if args.theme:
        if not theme_mgr.set_theme(args.theme):
            print(f"❌ Error: Unknown theme '{args.theme}'")
            print(f"   Available themes: {', '.join(theme_mgr.get_theme_names())}")
            sys.exit(1)

    parser = MarkdownParser(max_bullets=config.slide.max_bullet_points)
    content = parser.parse(markdown_text)

    renderer = PPTXRenderer(config)
    theme_mgr.apply_to_renderer(renderer)

    output_path = args.output or "output.pptx"
    renderer.render(content, output_path)

    print(f"✅ Successfully generated: {output_path}")
    print(f"   📊 Slides: {len(content.slides)}")
    print(f"   🎨 Theme: {theme_mgr.current_theme.display_name}")


def cmd_from_text(args):
    """从纯文本生成PPT"""
    config = AppConfig.load(args.config)
    theme_mgr = ThemeManager()
    if args.theme:
        theme_mgr.set_theme(args.theme)

    structurer = TextStructurer(max_bullets=config.slide.max_bullet_points)
    content = structurer.structure(args.input, title=args.title or "")

    renderer = PPTXRenderer(config)
    theme_mgr.apply_to_renderer(renderer)

    output_path = args.output or "output.pptx"
    renderer.render(content, output_path)

    print(f"✅ Successfully generated: {output_path}")
    print(f"   📊 Slides: {len(content.slides)}")
    print(f"   🎨 Theme: {theme_mgr.current_theme.display_name}")


def cmd_from_topic(args):
    """从主题通过AI生成PPT"""
    config = AppConfig.load(args.config)

    if not config.llm.api_key:
        print("❌ Error: API key is required for AI generation.")
        print("   Set it via environment variable:")
        print("   export SLIDEGENIUS_API_KEY=your_api_key")
        print("   export OPENAI_API_KEY=your_api_key")
        sys.exit(1)

    theme_mgr = ThemeManager()
    if args.theme:
        theme_mgr.set_theme(args.theme)

    print(f"🤖 Generating presentation with {config.llm.provider}/{config.llm.model}...")
    print(f"   Topic: {args.topic}")
    print(f"   Target slides: {args.slides}")

    engine = LLMEngine(config.llm)
    content = engine.generate_from_topic(
        args.topic,
        slide_count=args.slides,
        language=args.language or "auto",
    )

    renderer = PPTXRenderer(config)
    theme_mgr.apply_to_renderer(renderer)

    output_path = args.output or "output.pptx"
    renderer.render(content, output_path)

    print(f"✅ Successfully generated: {output_path}")
    print(f"   📊 Slides: {len(content.slides)}")
    print(f"   🎨 Theme: {theme_mgr.current_theme.display_name}")


def cmd_from_outline(args):
    """从大纲通过AI生成PPT"""
    config = AppConfig.load(args.config)

    if not config.llm.api_key:
        print("❌ Error: API key is required for AI generation.")
        print("   Set it via environment variable:")
        print("   export SLIDEGENIUS_API_KEY=your_api_key")
        sys.exit(1)

    theme_mgr = ThemeManager()
    if args.theme:
        theme_mgr.set_theme(args.theme)

    print(f"🤖 Generating presentation from outline...")

    engine = LLMEngine(config.llm)
    content = engine.generate_from_outline(args.outline)

    renderer = PPTXRenderer(config)
    theme_mgr.apply_to_renderer(renderer)

    output_path = args.output or "output.pptx"
    renderer.render(content, output_path)

    print(f"✅ Successfully generated: {output_path}")
    print(f"   📊 Slides: {len(content.slides)}")
    print(f"   🎨 Theme: {theme_mgr.current_theme.display_name}")


def cmd_themes(args):
    """列出所有可用主题"""
    theme_mgr = ThemeManager()
    themes = theme_mgr.list_themes()

    print("\n🎨 Available Themes")
    print("=" * 60)
    for name, theme in themes.items():
        marker = " ← current" if name == theme_mgr._current_theme_name else ""
        print(f"\n  📌 {name}{marker}")
        print(f"     {theme.display_name}")
        print(f"     {theme.description}")
        colors = theme.colors
        print(f"     Colors: {colors.primary} / {colors.secondary} / {colors.accent}")
    print()


def cmd_init(args):
    """初始化配置文件"""
    config_path = args.path or "slidegenius.json"
    config = AppConfig()
    config.save(config_path)
    print(f"✅ Configuration file created: {config_path}")
    print(f"   Edit this file to customize your settings.")
    print(f"   Or use environment variables for API keys.")


def main():
    parser = argparse.ArgumentParser(
        prog="slidegenius",
        description="SlideGenius-AI — AI-Powered Native Editable PPT Generation Engine",
        epilog="Examples:\n"
               "  slidegenius from-markdown slides.md -o presentation.pptx\n"
               "  slidegenius from-topic \"AI Trends 2025\" --slides 12 -o ai.pptx\n"
               "  slidegenius themes\n"
               "  slidegenius init",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("-v", "--version", action="version", version=f"%(prog)s {__version__}")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # from-markdown
    p_md = subparsers.add_parser("from-markdown", help="Generate PPT from Markdown file")
    p_md.add_argument("input", help="Input Markdown file path")
    p_md.add_argument("-o", "--output", help="Output PPTX file path")
    p_md.add_argument("-t", "--theme", help="Theme name")
    p_md.add_argument("-c", "--config", help="Configuration file path")
    p_md.set_defaults(func=cmd_from_markdown)

    # from-text
    p_text = subparsers.add_parser("from-text", help="Generate PPT from plain text")
    p_text.add_argument("input", help="Text content or topic")
    p_text.add_argument("--title", help="Presentation title")
    p_text.add_argument("-o", "--output", help="Output PPTX file path")
    p_text.add_argument("-t", "--theme", help="Theme name")
    p_text.add_argument("-c", "--config", help="Configuration file path")
    p_text.set_defaults(func=cmd_from_text)

    # from-topic
    p_topic = subparsers.add_parser("from-topic", help="Generate PPT from topic using AI")
    p_topic.add_argument("topic", help="Presentation topic")
    p_topic.add_argument("--slides", type=int, default=10, help="Target number of slides")
    p_topic.add_argument("--language", help="Content language (e.g., Chinese, English)")
    p_topic.add_argument("-o", "--output", help="Output PPTX file path")
    p_topic.add_argument("-t", "--theme", help="Theme name")
    p_topic.add_argument("-c", "--config", help="Configuration file path")
    p_topic.set_defaults(func=cmd_from_topic)

    # from-outline
    p_outline = subparsers.add_parser("from-outline", help="Generate PPT from outline using AI")
    p_outline.add_argument("outline", help="Presentation outline text")
    p_outline.add_argument("-o", "--output", help="Output PPTX file path")
    p_outline.add_argument("-t", "--theme", help="Theme name")
    p_outline.add_argument("-c", "--config", help="Configuration file path")
    p_outline.set_defaults(func=cmd_from_outline)

    # themes
    p_themes = subparsers.add_parser("themes", help="List available themes")
    p_themes.set_defaults(func=cmd_themes)

    # init
    p_init = subparsers.add_parser("init", help="Initialize configuration file")
    p_init.add_argument("-p", "--path", help="Configuration file path")
    p_init.set_defaults(func=cmd_init)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    args.func(args)


if __name__ == "__main__":
    main()
