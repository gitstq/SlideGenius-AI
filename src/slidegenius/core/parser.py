#!/usr/bin/env python3
"""
内容结构化引擎 - Content Structuring Engine
将原始文本/Markdown解析为结构化的幻灯片内容
"""

import re
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from enum import Enum


class SlideType(Enum):
    """幻灯片类型"""
    TITLE = "title"           # 标题页
    SECTION = "section"       # 章节分隔页
    CONTENT = "content"       # 内容页
    BULLET = "bullet"         # 要点列表页
    TWO_COLUMN = "two_column" # 双栏布局
    IMAGE = "image"           # 图片页
    TABLE = "table"           # 表格页
    QUOTE = "quote"           # 引用页
    ENDING = "ending"         # 结尾页


@dataclass
class SlideContent:
    """单张幻灯片内容"""
    slide_type: SlideType = SlideType.CONTENT
    title: str = ""
    subtitle: str = ""
    body: str = ""
    bullets: List[str] = field(default_factory=list)
    left_content: Optional[Dict[str, Any]] = None  # 双栏左栏
    right_content: Optional[Dict[str, Any]] = None  # 双栏右栏
    notes: str = ""  # 演讲者备注
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "slide_type": self.slide_type.value,
            "title": self.title,
            "subtitle": self.subtitle,
            "body": self.body,
            "bullets": self.bullets,
            "left_content": self.left_content,
            "right_content": self.right_content,
            "notes": self.notes,
            "metadata": self.metadata,
        }


@dataclass
class PresentationContent:
    """完整演示文稿内容"""
    title: str = ""
    author: str = ""
    subject: str = ""
    slides: List[SlideContent] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "author": self.author,
            "subject": self.subject,
            "slides": [s.to_dict() for s in self.slides],
            "metadata": self.metadata,
        }


class MarkdownParser:
    """Markdown解析器 - 将Markdown转换为结构化幻灯片内容"""

    def __init__(self, max_bullets: int = 6):
        self.max_bullets = max_bullets

    def parse(self, markdown_text: str) -> PresentationContent:
        """解析Markdown文本为演示文稿内容"""
        lines = markdown_text.strip().split("\n")
        presentation = PresentationContent()
        current_slide = None
        current_bullets = []
        in_code_block = False

        for line in lines:
            stripped = line.strip()

            # 跳过代码块
            if stripped.startswith("```"):
                in_code_block = not in_code_block
                continue
            if in_code_block:
                continue

            # 空行表示幻灯片分隔
            if not stripped:
                if current_slide:
                    current_slide.bullets = current_bullets[:self.max_bullets]
                    presentation.slides.append(current_slide)
                    current_slide = None
                    current_bullets = []
                continue

            # 一级标题 -> 演示文稿标题或章节分隔页
            if stripped.startswith("# ") and not stripped.startswith("## "):
                title_text = stripped[2:].strip()
                if not presentation.title:
                    presentation.title = title_text
                    current_slide = SlideContent(
                        slide_type=SlideType.TITLE,
                        title=title_text,
                    )
                else:
                    if current_slide:
                        current_slide.bullets = current_bullets[:self.max_bullets]
                        presentation.slides.append(current_slide)
                        current_bullets = []
                    current_slide = SlideContent(
                        slide_type=SlideType.SECTION,
                        title=title_text,
                    )
                continue

            # 二级标题 -> 幻灯片标题
            if stripped.startswith("## "):
                if current_slide:
                    current_slide.bullets = current_bullets[:self.max_bullets]
                    presentation.slides.append(current_slide)
                    current_bullets = []
                current_slide = SlideContent(
                    slide_type=SlideType.CONTENT,
                    title=stripped[3:].strip(),
                )
                continue

            # 三级标题 -> 子标题
            if stripped.startswith("### "):
                if current_slide:
                    current_slide.subtitle = stripped[4:].strip()
                continue

            # 无序列表
            if stripped.startswith("- ") or stripped.startswith("* "):
                bullet_text = stripped[2:].strip()
                # 处理加粗标记
                bullet_text = re.sub(r'\*\*(.+?)\*\*', r'\1', bullet_text)
                current_bullets.append(bullet_text)
                continue

            # 有序列表
            match = re.match(r'^(\d+)[.)]\s+(.+)$', stripped)
            if match:
                current_bullets.append(match.group(2).strip())
                continue

            # 引用块
            if stripped.startswith("> "):
                if current_slide:
                    current_slide.notes = stripped[2:].strip()
                continue

            # 水平线 -> 章节分隔
            if stripped in ("---", "***", "___"):
                if current_slide:
                    current_slide.bullets = current_bullets[:self.max_bullets]
                    presentation.slides.append(current_slide)
                    current_slide = None
                    current_bullets = []
                continue

            # 普通文本 -> 作为正文或备注
            if current_slide:
                if not current_slide.body:
                    current_slide.body = stripped
                else:
                    current_slide.body += "\n" + stripped

        # 处理最后一张幻灯片
        if current_slide:
            current_slide.bullets = current_bullets[:self.max_bullets]
            presentation.slides.append(current_slide)

        # 如果没有解析到任何幻灯片，创建默认标题页
        if not presentation.slides:
            presentation.slides.append(
                SlideContent(slide_type=SlideType.TITLE, title=presentation.title or "Untitled")
            )

        # 自动推断幻灯片类型
        self._infer_slide_types(presentation)

        return presentation

    def _infer_slide_types(self, presentation: PresentationContent) -> None:
        """根据内容自动推断幻灯片类型"""
        for i, slide in enumerate(presentation.slides):
            if slide.slide_type == SlideType.CONTENT:
                if slide.bullets and not slide.body:
                    slide.slide_type = SlideType.BULLET
                elif slide.body and slide.bullets:
                    slide.slide_type = SlideType.TWO_COLUMN
                    slide.left_content = {"title": slide.title, "body": slide.body}
                    slide.right_content = {"title": "要点", "bullets": slide.bullets}
                    slide.body = ""

        # 确保最后一张是结尾页
        if len(presentation.slides) > 1:
            last = presentation.slides[-1]
            if last.slide_type not in (SlideType.TITLE, SlideType.ENDING):
                presentation.slides.append(
                    SlideContent(
                        slide_type=SlideType.ENDING,
                        title="Thank You",
                        subtitle="谢谢观看",
                    )
                )


class TextStructurer:
    """纯文本结构化器 - 将普通文本段落转换为幻灯片"""

    def __init__(self, max_bullets: int = 6):
        self.max_bullets = max_bullets

    def structure(self, text: str, title: str = "") -> PresentationContent:
        """将纯文本结构化为演示文稿"""
        presentation = PresentationContent(title=title or "Presentation")

        # 按段落分割
        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]

        # 标题页
        if title:
            presentation.slides.append(
                SlideContent(slide_type=SlideType.TITLE, title=title)
            )

        # 内容页
        for para in paragraphs:
            lines = para.split("\n")
            slide_title = lines[0].strip() if lines else ""
            content_lines = lines[1:] if len(lines) > 1 else []

            bullets = []
            body_text = ""
            for line in content_lines:
                line = line.strip()
                if not line:
                    continue
                if line.startswith(("- ", "* ", "• ")):
                    bullets.append(line[2:].strip())
                elif re.match(r'^\d+[.)]\s', line):
                    bullets.append(re.sub(r'^\d+[.)]\s+', '', line))
                else:
                    body_text += line + " "

            slide = SlideContent(
                slide_type=SlideType.BULLET if bullets else SlideType.CONTENT,
                title=slide_title,
                body=body_text.strip(),
                bullets=bullets[:self.max_bullets],
            )
            presentation.slides.append(slide)

        # 结尾页
        presentation.slides.append(
            SlideContent(
                slide_type=SlideType.ENDING,
                title="Thank You",
                subtitle="谢谢观看",
            )
        )

        return presentation
