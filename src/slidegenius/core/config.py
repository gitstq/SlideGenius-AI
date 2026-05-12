#!/usr/bin/env python3
"""
核心配置模块 - Core Configuration
"""

import os
import json
from dataclasses import dataclass, field
from typing import Optional, List, Dict


@dataclass
class LLMConfig:
    """LLM后端配置"""
    provider: str = "openai"  # openai, deepseek, ollama, anthropic
    api_key: Optional[str] = None
    base_url: Optional[str] = None
    model: str = "gpt-4o-mini"
    temperature: float = 0.7
    max_tokens: int = 4096
    timeout: int = 60

    @classmethod
    def from_env(cls) -> "LLMConfig":
        """从环境变量加载配置"""
        return cls(
            provider=os.getenv("SLIDEGENIUS_LLM_PROVIDER", "openai"),
            api_key=os.getenv("SLIDEGENIUS_API_KEY") or os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("SLIDEGENIUS_BASE_URL"),
            model=os.getenv("SLIDEGENIUS_MODEL", "gpt-4o-mini"),
            temperature=float(os.getenv("SLIDEGENIUS_TEMPERATURE", "0.7")),
            max_tokens=int(os.getenv("SLIDEGENIUS_MAX_TOKENS", "4096")),
            timeout=int(os.getenv("SLIDEGENIUS_TIMEOUT", "60")),
        )


@dataclass
class SlideConfig:
    """幻灯片生成配置"""
    theme: str = "modern"  # 主题名称
    slide_width: int = 13_333_333  # EMU单位, 默认16:9
    slide_height: int = 7_500_000
    font_family: str = "Microsoft YaHei"
    font_size_title: int = 36
    font_size_subtitle: int = 24
    font_size_body: int = 18
    font_size_small: int = 14
    max_bullet_points: int = 6
    include_page_numbers: bool = True
    include_section_dividers: bool = True
    output_dir: str = "./output"


@dataclass
class AppConfig:
    """应用全局配置"""
    llm: LLMConfig = field(default_factory=LLMConfig)
    slide: SlideConfig = field(default_factory=SlideConfig)
    config_path: Optional[str] = None

    @classmethod
    def load(cls, config_path: Optional[str] = None) -> "AppConfig":
        """加载配置文件"""
        config = cls()
        if config_path and os.path.exists(config_path):
            with open(config_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if "llm" in data:
                for k, v in data["llm"].items():
                    if hasattr(config.llm, k):
                        setattr(config.llm, k, v)
            if "slide" in data:
                for k, v in data["slide"].items():
                    if hasattr(config.slide, k):
                        setattr(config.slide, k, v)
        # 环境变量覆盖
        env_llm = LLMConfig.from_env()
        if env_llm.api_key:
            config.llm.api_key = env_llm.api_key
        if env_llm.base_url:
            config.llm.base_url = env_llm.base_url
        return config

    def save(self, path: str) -> None:
        """保存配置到文件"""
        data = {
            "llm": {
                "provider": self.llm.provider,
                "base_url": self.llm.base_url,
                "model": self.llm.model,
                "temperature": self.llm.temperature,
                "max_tokens": self.llm.max_tokens,
            },
            "slide": {
                "theme": self.slide.theme,
                "font_family": self.slide.font_family,
                "font_size_title": self.slide.font_size_title,
                "font_size_subtitle": self.slide.font_size_subtitle,
                "font_size_body": self.slide.font_size_body,
                "max_bullet_points": self.slide.max_bullet_points,
                "include_page_numbers": self.slide.include_page_numbers,
            },
        }
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)


# 默认支持的LLM提供商
SUPPORTED_PROVIDERS = {
    "openai": {
        "default_model": "gpt-4o-mini",
        "default_base_url": "https://api.openai.com/v1",
    },
    "deepseek": {
        "default_model": "deepseek-chat",
        "default_base_url": "https://api.deepseek.com/v1",
    },
    "ollama": {
        "default_model": "llama3",
        "default_base_url": "http://localhost:11434/v1",
    },
    "anthropic": {
        "default_model": "claude-3-haiku-20240307",
        "default_base_url": "https://api.anthropic.com/v1",
    },
    "zhipu": {
        "default_model": "glm-4-flash",
        "default_base_url": "https://open.bigmodel.cn/api/paas/v4",
    },
}
