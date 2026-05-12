#!/usr/bin/env python3
"""
PPTX渲染引擎 - PPTX Rendering Engine
将结构化内容渲染为原生可编辑的PPTX文件
"""

import os
from typing import Optional, Dict, Any, List
from dataclasses import dataclass

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt, Emu
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from pptx.enum.shapes import MSO_SHAPE
    HAS_PPTX = True
except ImportError:
    HAS_PPTX = False

from .parser import (
    PresentationContent, SlideContent, SlideType,
)


@dataclass
class ThemeColors:
    """主题颜色配置"""
    primary: str = "#2563EB"       # 主色
    secondary: str = "#7C3AED"     # 辅助色
    accent: str = "#F59E0B"        # 强调色
    background: str = "#FFFFFF"    # 背景色
    text_primary: str = "#1F2937"  # 主文本色
    text_secondary: str = "#6B7280"  # 辅助文本色
    text_light: str = "#FFFFFF"    # 浅色文本
    divider: str = "#E5E7EB"       # 分隔线色
    success: str = "#10B981"       # 成功色
    warning: str = "#F59E0B"       # 警告色
    error: str = "#EF4444"         # 错误色


def hex_to_rgb(hex_color: str) -> RGBColor:
    """将十六进制颜色转换为RGBColor"""
    hex_color = hex_color.lstrip("#")
    return RGBColor(
        int(hex_color[0:2], 16),
        int(hex_color[2:4], 16),
        int(hex_color[4:6], 16),
    )


class PPTXRenderer:
    """PPTX渲染器 - 生成原生可编辑的PPTX文件"""

    def __init__(self, config=None):
        if not HAS_PPTX:
            raise ImportError(
                "python-pptx is required. Install it with: pip install python-pptx"
            )
        self.config = config
        self.colors = ThemeColors()
        self._prs = None

    def render(self, content: PresentationContent, output_path: str) -> str:
        """渲染演示文稿内容为PPTX文件"""
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

        self._prs = Presentation()
        self._prs.slide_width = Emu(13_333_333)   # 16:9
        self._prs.slide_height = Emu(7_500_000)

        for i, slide_data in enumerate(content.slides):
            self._render_slide(slide_data, i + 1, len(content.slides))

        self._prs.save(output_path)
        return output_path

    def _add_blank_slide(self) -> Any:
        """添加空白幻灯片"""
        layout = self._prs.slide_layouts[6]  # 空白布局
        return self._prs.slides.add_slide(layout)

    def _add_shape(self, slide, shape_type, left, top, width, height):
        """添加形状"""
        return slide.shapes.add_shape(shape_type, left, top, width, height)

    def _add_textbox(self, slide, left, top, width, height, text, font_size=18,
                     font_color=None, bold=False, alignment=PP_ALIGN.LEFT,
                     font_name=None, line_spacing=1.2):
        """添加文本框"""
        txBox = slide.shapes.add_textbox(left, top, width, height)
        tf = txBox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.font.size = Pt(font_size)
        p.font.color.rgb = hex_to_rgb(font_color or self.colors.text_primary)
        p.font.bold = bold
        p.font.name = font_name or self.config.slide.font_family if self.config else "Microsoft YaHei"
        p.alignment = alignment
        p.space_after = Pt(0)
        p.space_before = Pt(0)
        if line_spacing != 1.0:
            p.line_spacing = Pt(font_size * line_spacing)
        return txBox

    def _add_bullet_textbox(self, slide, left, top, width, height, bullets,
                            font_size=18, font_color=None, font_name=None):
        """添加带要点的文本框"""
        txBox = slide.shapes.add_textbox(left, top, width, height)
        tf = txBox.text_frame
        tf.word_wrap = True

        for i, bullet in enumerate(bullets):
            if i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()

            p.text = bullet
            p.font.size = Pt(font_size)
            p.font.color.rgb = hex_to_rgb(font_color or self.colors.text_primary)
            p.font.name = font_name or self.config.slide.font_family if self.config else "Microsoft YaHei"
            p.space_after = Pt(8)
            p.level = 0

            # 添加项目符号
            pPr = p._pPr
            if pPr is None:
                from pptx.oxml.ns import qn
                pPr = p._p.get_or_add_pPr()
            from pptx.oxml.ns import qn
            from lxml import etree
            buChar = etree.SubElement(pPr, qn('a:buChar'))
            buChar.set('char', '●')

        return txBox

    def _add_background(self, slide, color_hex: str):
        """设置幻灯片背景色"""
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = hex_to_rgb(color_hex)

    def _add_decorative_bar(self, slide, left, top, width, height, color_hex: str):
        """添加装饰条"""
        shape = self._add_shape(slide, MSO_SHAPE.RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = hex_to_rgb(color_hex)
        shape.line.fill.background()
        return shape

    def _render_slide(self, slide_data: SlideContent, index: int, total: int):
        """渲染单张幻灯片"""
        handler = {
            SlideType.TITLE: self._render_title_slide,
            SlideType.SECTION: self._render_section_slide,
            SlideType.CONTENT: self._render_content_slide,
            SlideType.BULLET: self._render_bullet_slide,
            SlideType.TWO_COLUMN: self._render_two_column_slide,
            SlideType.ENDING: self._render_ending_slide,
        }.get(slide_data.slide_type, self._render_content_slide)

        handler(slide_data, index, total)

    def _render_title_slide(self, slide_data: SlideContent, index: int, total: int):
        """渲染标题页"""
        slide = self._add_blank_slide()
        self._add_background(slide, self.colors.background)

        # 左侧装饰条
        self._add_decorative_bar(slide, Emu(0), Emu(0), Emu(400_000), Emu(7_500_000), self.colors.primary)

        # 底部装饰条
        self._add_decorative_bar(slide, Emu(0), Emu(6_800_000), Emu(13_333_333), Emu(700_000), self.colors.primary)

        # 主标题
        self._add_textbox(
            slide, Emu(800_000), Emu(2_200_000), Emu(11_500_000), Emu(1_500_000),
            slide_data.title or "Untitled Presentation",
            font_size=44, font_color=self.colors.text_primary, bold=True,
            alignment=PP_ALIGN.LEFT,
        )

        # 副标题
        if slide_data.subtitle or slide_data.body:
            self._add_textbox(
                slide, Emu(800_000), Emu(3_800_000), Emu(11_500_000), Emu(800_000),
                slide_data.subtitle or slide_data.body,
                font_size=24, font_color=self.colors.text_secondary,
                alignment=PP_ALIGN.LEFT,
            )

        # 页码
        if self.config and self.config.slide.include_page_numbers:
            self._add_textbox(
                slide, Emu(12_000_000), Emu(7_000_000), Emu(1_000_000), Emu(300_000),
                str(index), font_size=12, font_color=self.colors.text_light,
                alignment=PP_ALIGN.RIGHT,
            )

    def _render_section_slide(self, slide_data: SlideContent, index: int, total: int):
        """渲染章节分隔页"""
        slide = self._add_blank_slide()
        self._add_background(slide, self.colors.primary)

        # 章节标题
        self._add_textbox(
            slide, Emu(1_000_000), Emu(2_800_000), Emu(11_333_333), Emu(1_500_000),
            slide_data.title,
            font_size=40, font_color=self.colors.text_light, bold=True,
            alignment=PP_ALIGN.CENTER,
        )

        # 装饰线
        self._add_decorative_bar(
            slide, Emu(5_500_000), Emu(4_500_000), Emu(2_333_333), Emu(50_000),
            self.colors.accent,
        )

        # 页码
        if self.config and self.config.slide.include_page_numbers:
            self._add_textbox(
                slide, Emu(12_000_000), Emu(7_000_000), Emu(1_000_000), Emu(300_000),
                str(index), font_size=12, font_color=self.colors.text_light,
                alignment=PP_ALIGN.RIGHT,
            )

    def _render_content_slide(self, slide_data: SlideContent, index: int, total: int):
        """渲染内容页"""
        slide = self._add_blank_slide()
        self._add_background(slide, self.colors.background)

        # 顶部装饰条
        self._add_decorative_bar(slide, Emu(0), Emu(0), Emu(13_333_333), Emu(80_000), self.colors.primary)

        # 标题
        self._add_textbox(
            slide, Emu(600_000), Emu(300_000), Emu(12_000_000), Emu(800_000),
            slide_data.title,
            font_size=32, font_color=self.colors.text_primary, bold=True,
            alignment=PP_ALIGN.LEFT,
        )

        # 分隔线
        self._add_decorative_bar(
            slide, Emu(600_000), Emu(1_100_000), Emu(2_000_000), Emu(30_000),
            self.colors.accent,
        )

        # 正文内容
        y_offset = Emu(1_400_000)
        if slide_data.body:
            self._add_textbox(
                slide, Emu(600_000), y_offset, Emu(12_000_000), Emu(5_500_000),
                slide_data.body,
                font_size=20, font_color=self.colors.text_primary,
                alignment=PP_ALIGN.LEFT,
            )

        # 页码
        if self.config and self.config.slide.include_page_numbers:
            self._add_textbox(
                slide, Emu(12_000_000), Emu(7_000_000), Emu(1_000_000), Emu(300_000),
                str(index), font_size=12, font_color=self.colors.text_secondary,
                alignment=PP_ALIGN.RIGHT,
            )

    def _render_bullet_slide(self, slide_data: SlideContent, index: int, total: int):
        """渲染要点列表页"""
        slide = self._add_blank_slide()
        self._add_background(slide, self.colors.background)

        # 顶部装饰条
        self._add_decorative_bar(slide, Emu(0), Emu(0), Emu(13_333_333), Emu(80_000), self.colors.primary)

        # 标题
        self._add_textbox(
            slide, Emu(600_000), Emu(300_000), Emu(12_000_000), Emu(800_000),
            slide_data.title,
            font_size=32, font_color=self.colors.text_primary, bold=True,
            alignment=PP_ALIGN.LEFT,
        )

        # 分隔线
        self._add_decorative_bar(
            slide, Emu(600_000), Emu(1_100_000), Emu(2_000_000), Emu(30_000),
            self.colors.accent,
        )

        # 要点列表
        if slide_data.bullets:
            self._add_bullet_textbox(
                slide, Emu(800_000), Emu(1_500_000), Emu(11_500_000), Emu(5_000_000),
                slide_data.bullets,
                font_size=20, font_color=self.colors.text_primary,
            )

        # 正文补充
        if slide_data.body:
            self._add_textbox(
                slide, Emu(600_000), Emu(5_800_000), Emu(12_000_000), Emu(1_000_000),
                slide_data.body,
                font_size=16, font_color=self.colors.text_secondary,
            )

        # 页码
        if self.config and self.config.slide.include_page_numbers:
            self._add_textbox(
                slide, Emu(12_000_000), Emu(7_000_000), Emu(1_000_000), Emu(300_000),
                str(index), font_size=12, font_color=self.colors.text_secondary,
                alignment=PP_ALIGN.RIGHT,
            )

    def _render_two_column_slide(self, slide_data: SlideContent, index: int, total: int):
        """渲染双栏布局页"""
        slide = self._add_blank_slide()
        self._add_background(slide, self.colors.background)

        # 顶部装饰条
        self._add_decorative_bar(slide, Emu(0), Emu(0), Emu(13_333_333), Emu(80_000), self.colors.primary)

        # 标题
        self._add_textbox(
            slide, Emu(600_000), Emu(300_000), Emu(12_000_000), Emu(800_000),
            slide_data.title,
            font_size=32, font_color=self.colors.text_primary, bold=True,
            alignment=PP_ALIGN.LEFT,
        )

        # 分隔线
        self._add_decorative_bar(
            slide, Emu(600_000), Emu(1_100_000), Emu(2_000_000), Emu(30_000),
            self.colors.accent,
        )

        # 左栏
        if slide_data.left_content:
            left = slide_data.left_content
            if left.get("title"):
                self._add_textbox(
                    slide, Emu(600_000), Emu(1_400_000), Emu(5_800_000), Emu(500_000),
                    left["title"], font_size=22, font_color=self.colors.secondary, bold=True,
                )
            if left.get("body"):
                self._add_textbox(
                    slide, Emu(600_000), Emu(2_000_000), Emu(5_800_000), Emu(4_500_000),
                    left["body"], font_size=18, font_color=self.colors.text_primary,
                )
            if left.get("bullets"):
                self._add_bullet_textbox(
                    slide, Emu(800_000), Emu(2_000_000), Emu(5_500_000), Emu(4_500_000),
                    left["bullets"], font_size=18,
                )

        # 中间分隔线
        self._add_decorative_bar(
            slide, Emu(6_500_000), Emu(1_500_000), Emu(20_000), Emu(5_000_000),
            self.colors.divider,
        )

        # 右栏
        if slide_data.right_content:
            right = slide_data.right_content
            if right.get("title"):
                self._add_textbox(
                    slide, Emu(6_800_000), Emu(1_400_000), Emu(5_800_000), Emu(500_000),
                    right["title"], font_size=22, font_color=self.colors.secondary, bold=True,
                )
            if right.get("body"):
                self._add_textbox(
                    slide, Emu(6_800_000), Emu(2_000_000), Emu(5_800_000), Emu(4_500_000),
                    right["body"], font_size=18, font_color=self.colors.text_primary,
                )
            if right.get("bullets"):
                self._add_bullet_textbox(
                    slide, Emu(7_000_000), Emu(2_000_000), Emu(5_500_000), Emu(4_500_000),
                    right["bullets"], font_size=18,
                )

        # 页码
        if self.config and self.config.slide.include_page_numbers:
            self._add_textbox(
                slide, Emu(12_000_000), Emu(7_000_000), Emu(1_000_000), Emu(300_000),
                str(index), font_size=12, font_color=self.colors.text_secondary,
                alignment=PP_ALIGN.RIGHT,
            )

    def _render_ending_slide(self, slide_data: SlideContent, index: int, total: int):
        """渲染结尾页"""
        slide = self._add_blank_slide()
        self._add_background(slide, self.colors.primary)

        # 主标题
        self._add_textbox(
            slide, Emu(1_000_000), Emu(2_500_000), Emu(11_333_333), Emu(1_500_000),
            slide_data.title or "Thank You",
            font_size=48, font_color=self.colors.text_light, bold=True,
            alignment=PP_ALIGN.CENTER,
        )

        # 副标题
        if slide_data.subtitle:
            self._add_textbox(
                slide, Emu(1_000_000), Emu(4_200_000), Emu(11_333_333), Emu(800_000),
                slide_data.subtitle,
                font_size=28, font_color=self.colors.text_light,
                alignment=PP_ALIGN.CENTER,
            )

        # 装饰线
        self._add_decorative_bar(
            slide, Emu(5_500_000), Emu(5_200_000), Emu(2_333_333), Emu(50_000),
            self.colors.accent,
        )
