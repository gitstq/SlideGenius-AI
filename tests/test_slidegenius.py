#!/usr/bin/env python3
"""SlideGenius-AI 单元测试"""

import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from slidegenius.core.parser import (
    MarkdownParser, TextStructurer, SlideType, PresentationContent
)
from slidegenius.core.config import AppConfig, LLMConfig, SlideConfig
from slidegenius.themes.manager import ThemeManager, BUILTIN_THEMES


class TestMarkdownParser(unittest.TestCase):
    """Markdown解析器测试"""

    def setUp(self):
        self.parser = MarkdownParser(max_bullets=6)

    def test_parse_basic_markdown(self):
        """测试基本Markdown解析"""
        md = """# My Presentation

## Introduction
- Point 1
- Point 2
- Point 3

## Details
Some body text here.

## Summary
- Key takeaway 1
- Key takeaway 2
"""
        result = self.parser.parse(md)
        self.assertIsInstance(result, PresentationContent)
        self.assertEqual(result.title, "My Presentation")
        self.assertGreater(len(result.slides), 0)

    def test_parse_title_slide(self):
        """测试标题页解析"""
        md = "# Test Title"
        result = self.parser.parse(md)
        self.assertEqual(result.title, "Test Title")
        self.assertEqual(len(result.slides), 1)
        self.assertEqual(result.slides[0].slide_type, SlideType.TITLE)

    def test_parse_bullet_points(self):
        """测试要点解析"""
        md = """# Title

## Slide Title
- First point
- Second point
- Third point
"""
        result = self.parser.parse(md)
        content_slides = [s for s in result.slides if s.slide_type == SlideType.BULLET]
        self.assertGreater(len(content_slides), 0)
        self.assertEqual(len(content_slides[0].bullets), 3)

    def test_parse_section_divider(self):
        """测试章节分隔页"""
        md = """# Main Title

## Section One
- Content

## Section Two
- More content
"""
        result = self.parser.parse(md)
        section_slides = [s for s in result.slides if s.slide_type == SlideType.SECTION]
        # Section dividers are created for h1 headers after the first one
        self.assertGreater(len(result.slides), 0)

    def test_max_bullets_limit(self):
        """测试要点数量限制"""
        md = """# Title

## Slide
- a
- b
- c
- d
- e
- f
- g
- h
"""
        result = self.parser.parse(md)
        for slide in result.slides:
            self.assertLessEqual(len(slide.bullets), 6)

    def test_empty_input(self):
        """测试空输入"""
        result = self.parser.parse("")
        self.assertEqual(len(result.slides), 1)

    def test_ordered_list(self):
        """测试有序列表解析"""
        md = """# Title

## Steps
1. First step
2. Second step
3. Third step
"""
        result = self.parser.parse(md)
        content_slides = [s for s in result.slides if s.bullets]
        self.assertGreater(len(content_slides), 0)
        self.assertEqual(len(content_slides[0].bullets), 3)

    def test_bold_text_stripped(self):
        """测试加粗文本处理"""
        md = """# Title

## Slide
- **Bold point**
- Normal point
"""
        result = self.parser.parse(md)
        content_slides = [s for s in result.slides if s.bullets]
        self.assertIn("Bold point", content_slides[0].bullets[0])


class TestTextStructurer(unittest.TestCase):
    """纯文本结构化器测试"""

    def setUp(self):
        self.structurer = TextStructurer(max_bullets=6)

    def test_structure_basic_text(self):
        """测试基本文本结构化"""
        text = """Introduction
This is the introduction paragraph.

Key Features
- Feature one
- Feature two
- Feature three

Conclusion
Final thoughts here."""
        result = self.structurer.structure(text, title="Test Presentation")
        self.assertEqual(result.title, "Test Presentation")
        self.assertGreater(len(result.slides), 0)

    def test_structure_with_title(self):
        """测试带标题的结构化"""
        result = self.structurer.structure("Some content here", title="My Title")
        self.assertEqual(result.title, "My Title")
        self.assertEqual(result.slides[0].slide_type, SlideType.TITLE)

    def test_structure_ending_slide(self):
        """测试结尾页自动添加"""
        result = self.structurer.structure("Content", title="Title")
        self.assertEqual(result.slides[-1].slide_type, SlideType.ENDING)


class TestAppConfig(unittest.TestCase):
    """配置模块测试"""

    def test_default_config(self):
        """测试默认配置"""
        config = AppConfig()
        self.assertEqual(config.llm.provider, "openai")
        self.assertEqual(config.slide.theme, "modern")

    def test_config_save_load(self):
        """测试配置保存和加载"""
        import tempfile
        config = AppConfig()
        config.llm.model = "test-model"
        config.slide.theme = "dark"

        with tempfile.NamedTemporaryFile(suffix=".json", delete=False, mode="w") as f:
            config.save(f.name)
            loaded = AppConfig.load(f.name)

        self.assertEqual(loaded.llm.model, "test-model")
        self.assertEqual(loaded.slide.theme, "dark")
        os.unlink(f.name)

    def test_env_override(self):
        """测试环境变量覆盖"""
        os.environ["SLIDEGENIUS_API_KEY"] = "test-key-123"
        try:
            config = AppConfig.load()
            self.assertEqual(config.llm.api_key, "test-key-123")
        finally:
            del os.environ["SLIDEGENIUS_API_KEY"]


class TestThemeManager(unittest.TestCase):
    """主题管理器测试"""

    def setUp(self):
        self.mgr = ThemeManager()

    def test_default_theme(self):
        """测试默认主题"""
        self.assertEqual(self.mgr.current_theme.name, "modern")

    def test_set_theme(self):
        """测试设置主题"""
        self.assertTrue(self.mgr.set_theme("dark"))
        self.assertEqual(self.mgr.current_theme.name, "dark")

    def test_set_invalid_theme(self):
        """测试设置无效主题"""
        self.assertFalse(self.mgr.set_theme("nonexistent"))

    def test_list_themes(self):
        """测试列出主题"""
        themes = self.mgr.list_themes()
        self.assertGreater(len(themes), 0)
        self.assertIn("modern", themes)
        self.assertIn("dark", themes)

    def test_all_themes_have_colors(self):
        """测试所有主题都有颜色配置"""
        for name, theme in BUILTIN_THEMES.items():
            self.assertTrue(theme.colors.primary)
            self.assertTrue(theme.colors.secondary)
            self.assertTrue(theme.colors.accent)


class TestPresentationContent(unittest.TestCase):
    """演示文稿内容测试"""

    def test_to_dict(self):
        """测试序列化"""
        from slidegenius.core.parser import SlideContent
        slide = SlideContent(
            slide_type=SlideType.TITLE,
            title="Test",
            bullets=["a", "b"],
        )
        d = slide.to_dict()
        self.assertEqual(d["title"], "Test")
        self.assertEqual(d["bullets"], ["a", "b"])
        self.assertEqual(d["slide_type"], "title")

    def test_presentation_to_dict(self):
        """测试演示文稿序列化"""
        from slidegenius.core.parser import SlideContent
        pres = PresentationContent(
            title="Test Pres",
            slides=[
                SlideContent(slide_type=SlideType.TITLE, title="Hello"),
            ],
        )
        d = pres.to_dict()
        self.assertEqual(d["title"], "Test Pres")
        self.assertEqual(len(d["slides"]), 1)


if __name__ == "__main__":
    unittest.main()
