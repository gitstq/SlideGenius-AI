#!/usr/bin/env python3
"""
主题管理模块 - Theme Management
内置多种专业PPT主题
"""

from dataclasses import dataclass, field
from typing import Dict, Optional
from slidegenius.core.renderer import ThemeColors


@dataclass
class Theme:
    """PPT主题定义"""
    name: str
    display_name: str
    description: str
    colors: ThemeColors
    font_family: str = "Microsoft YaHei"
    font_family_en: str = "Calibri"
    slide_width: int = 13_333_333
    slide_height: int = 7_500_000


# 内置主题库
BUILTIN_THEMES: Dict[str, Theme] = {
    "modern": Theme(
        name="modern",
        display_name="Modern Blue",
        description="现代蓝色商务风格 - 适合科技、商业演示",
        colors=ThemeColors(
            primary="#2563EB",
            secondary="#7C3AED",
            accent="#F59E0B",
            background="#FFFFFF",
            text_primary="#1F2937",
            text_secondary="#6B7280",
            text_light="#FFFFFF",
            divider="#E5E7EB",
        ),
    ),
    "dark": Theme(
        name="dark",
        display_name="Dark Professional",
        description="深色专业风格 - 适合高端演示、夜间场景",
        colors=ThemeColors(
            primary="#3B82F6",
            secondary="#8B5CF6",
            accent="#F59E0B",
            background="#1A1A2E",
            text_primary="#E5E7EB",
            text_secondary="#9CA3AF",
            text_light="#FFFFFF",
            divider="#374151",
        ),
    ),
    "nature": Theme(
        name="nature",
        display_name="Nature Green",
        description="自然绿色风格 - 适合环保、健康、教育主题",
        colors=ThemeColors(
            primary="#059669",
            secondary="#0D9488",
            accent="#D97706",
            background="#FFFFFF",
            text_primary="#1F2937",
            text_secondary="#6B7280",
            text_light="#FFFFFF",
            divider="#D1FAE5",
        ),
    ),
    "elegant": Theme(
        name="elegant",
        display_name="Elegant Purple",
        description="优雅紫色风格 - 适合创意、设计、艺术主题",
        colors=ThemeColors(
            primary="#7C3AED",
            secondary="#EC4899",
            accent="#F59E0B",
            background="#FFFFFF",
            text_primary="#1F2937",
            text_secondary="#6B7280",
            text_light="#FFFFFF",
            divider="#EDE9FE",
        ),
    ),
    "warm": Theme(
        name="warm",
        display_name="Warm Sunset",
        description="暖色日落风格 - 适合旅游、美食、生活方式主题",
        colors=ThemeColors(
            primary="#EA580C",
            secondary="#DC2626",
            accent="#FBBF24",
            background="#FFFBEB",
            text_primary="#1C1917",
            text_secondary="#78716C",
            text_light="#FFFFFF",
            divider="#FED7AA",
        ),
    ),
    "ocean": Theme(
        name="ocean",
        display_name="Ocean Deep",
        description="深海蓝色风格 - 适合数据、科技、金融主题",
        colors=ThemeColors(
            primary="#0369A1",
            secondary="#0E7490",
            accent="#06B6D4",
            background="#FFFFFF",
            text_primary="#0F172A",
            text_secondary="#64748B",
            text_light="#FFFFFF",
            divider="#BAE6FD",
        ),
    ),
    "minimal": Theme(
        name="minimal",
        display_name="Minimal Clean",
        description="极简风格 - 适合学术、报告、正式场合",
        colors=ThemeColors(
            primary="#374151",
            secondary="#6B7280",
            accent="#3B82F6",
            background="#FFFFFF",
            text_primary="#111827",
            text_secondary="#6B7280",
            text_light="#FFFFFF",
            divider="#F3F4F6",
        ),
    ),
    "gradient": Theme(
        name="gradient",
        display_name="Gradient Vibrant",
        description="渐变活力风格 - 适合创意、营销、产品发布",
        colors=ThemeColors(
            primary="#6366F1",
            secondary="#8B5CF6",
            accent="#EC4899",
            background="#FFFFFF",
            text_primary="#1F2937",
            text_secondary="#6B7280",
            text_light="#FFFFFF",
            divider="#E0E7FF",
        ),
    ),
}


class ThemeManager:
    """主题管理器"""

    def __init__(self):
        self._themes = dict(BUILTIN_THEMES)
        self._current_theme_name = "modern"

    @property
    def current_theme(self) -> Theme:
        """获取当前主题"""
        return self._themes[self._current_theme_name]

    def get_theme(self, name: str) -> Optional[Theme]:
        """获取指定主题"""
        return self._themes.get(name)

    def set_theme(self, name: str) -> bool:
        """设置当前主题"""
        if name in self._themes:
            self._current_theme_name = name
            return True
        return False

    def list_themes(self) -> Dict[str, Theme]:
        """列出所有可用主题"""
        return dict(self._themes)

    def get_theme_names(self) -> list:
        """获取所有主题名称"""
        return list(self._themes.keys())

    def register_theme(self, theme: Theme) -> None:
        """注册自定义主题"""
        self._themes[theme.name] = theme

    def apply_to_renderer(self, renderer) -> None:
        """将当前主题应用到渲染器"""
        theme = self.current_theme
        renderer.colors = theme.colors
