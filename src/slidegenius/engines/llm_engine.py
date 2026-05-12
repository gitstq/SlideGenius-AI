#!/usr/bin/env python3
"""
LLM内容生成引擎 - LLM Content Generation Engine
使用大语言模型从主题/大纲生成结构化幻灯片内容
"""

import json
import re
from typing import Optional, Dict, Any, List
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
import ssl

from slidegenius.core.parser import PresentationContent, SlideContent, SlideType
from slidegenius.core.config import LLMConfig, SUPPORTED_PROVIDERS


class LLMEngine:
    """LLM内容生成引擎"""

    SYSTEM_PROMPT = """You are a professional presentation content designer. Your task is to generate structured slide content from a given topic or outline.

You MUST respond with valid JSON in the following format:
{
  "title": "Presentation Title",
  "author": "",
  "subject": "",
  "slides": [
    {
      "slide_type": "title|section|content|bullet|two_column|ending",
      "title": "Slide Title",
      "subtitle": "Optional Subtitle",
      "body": "Optional body text",
      "bullets": ["Point 1", "Point 2", "Point 3"],
      "notes": "Speaker notes"
    }
  ]
}

Rules:
1. First slide must be type "title"
2. Use "section" slides to separate major topics
3. Use "bullet" for lists of key points (3-6 bullets per slide)
4. Use "content" for detailed text content
5. Use "two_column" for comparisons or side-by-side content
6. Last slide should be type "ending" with "Thank You"
7. Keep each slide focused on ONE main idea
8. Use clear, concise language
9. Content language should match the input language
10. Respond with JSON ONLY, no markdown code blocks"""

    def __init__(self, config: LLMConfig):
        self.config = config
        self._ctx = ssl.create_default_context()

    def _build_headers(self) -> Dict[str, str]:
        """构建API请求头"""
        headers = {
            "Content-Type": "application/json",
        }
        if self.config.provider == "anthropic":
            headers["x-api-key"] = self.config.api_key or ""
            headers["anthropic-version"] = "2023-06-01"
        else:
            headers["Authorization"] = f"Bearer {self.config.api_key or ''}"
        return headers

    def _build_payload(self, user_message: str) -> Dict[str, Any]:
        """构建API请求体"""
        if self.config.provider == "anthropic":
            return {
                "model": self.config.model,
                "max_tokens": self.config.max_tokens,
                "system": self.SYSTEM_PROMPT,
                "messages": [{"role": "user", "content": user_message}],
            }
        return {
            "model": self.config.model,
            "temperature": self.config.temperature,
            "max_tokens": self.config.max_tokens,
            "messages": [
                {"role": "system", "content": self.SYSTEM_PROMPT},
                {"role": "user", "content": user_message},
            ],
        }

    def _build_url(self) -> str:
        """构建API URL"""
        base = self.config.base_url
        if not base:
            provider_info = SUPPORTED_PROVIDERS.get(self.config.provider, {})
            base = provider_info.get("default_base_url", "https://api.openai.com/v1")

        if self.config.provider == "anthropic":
            return f"{base}/messages"
        return f"{base}/chat/completions"

    def _call_api(self, user_message: str) -> str:
        """调用LLM API"""
        url = self._build_url()
        headers = self._build_headers()
        payload = self._build_payload(user_message)

        data = json.dumps(payload).encode("utf-8")
        req = Request(url, data=data, headers=headers, method="POST")

        try:
            with urlopen(req, timeout=self.config.timeout, context=self._ctx) as resp:
                result = json.loads(resp.read().decode("utf-8"))
        except HTTPError as e:
            error_body = e.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"LLM API error ({e.code}): {error_body}") from e
        except URLError as e:
            raise RuntimeError(f"LLM API connection error: {e.reason}") from e

        # 解析响应
        if self.config.provider == "anthropic":
            return result["content"][0]["text"]
        return result["choices"][0]["message"]["content"]

    def _parse_response(self, response_text: str) -> PresentationContent:
        """解析LLM响应为结构化内容"""
        # 清理可能的markdown代码块标记
        cleaned = response_text.strip()
        cleaned = re.sub(r'^```(?:json)?\s*', '', cleaned)
        cleaned = re.sub(r'\s*```$', '', cleaned)
        cleaned = cleaned.strip()

        try:
            data = json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to parse LLM response as JSON: {e}\nResponse: {cleaned[:500]}") from e

        presentation = PresentationContent(
            title=data.get("title", "Untitled"),
            author=data.get("author", ""),
            subject=data.get("subject", ""),
        )

        for slide_data in data.get("slides", []):
            slide_type_str = slide_data.get("slide_type", "content")
            try:
                slide_type = SlideType(slide_type_str)
            except ValueError:
                slide_type = SlideType.CONTENT

            slide = SlideContent(
                slide_type=slide_type,
                title=slide_data.get("title", ""),
                subtitle=slide_data.get("subtitle", ""),
                body=slide_data.get("body", ""),
                bullets=slide_data.get("bullets", []),
                notes=slide_data.get("notes", ""),
                metadata=slide_data.get("metadata", {}),
            )
            presentation.slides.append(slide)

        return presentation

    def generate_from_topic(self, topic: str, slide_count: int = 10,
                            language: str = "auto") -> PresentationContent:
        """从主题生成演示文稿内容"""
        lang_instruction = ""
        if language != "auto":
            lang_instruction = f"\n\nIMPORTANT: Generate all content in {language}."

        user_message = f"""Please create a professional presentation about: {topic}

Requirements:
- Total slides: {slide_count} (including title and ending slides)
- Include clear structure with sections
- Each content slide should have 3-6 key points
- Make content informative and engaging
- Use professional business language{lang_instruction}

Generate the presentation content as JSON."""

        response = self._call_api(user_message)
        return self._parse_response(response)

    def generate_from_outline(self, outline: str) -> PresentationContent:
        """从大纲生成演示文稿内容"""
        user_message = f"""Please create a detailed presentation based on this outline:

{outline}

Requirements:
- Expand each outline point into a complete slide
- Add appropriate transitions and section dividers
- Include speaker notes for key slides
- Keep bullet points concise (one line each)
- Make the content flow naturally

Generate the presentation content as JSON."""

        response = self._call_api(user_message)
        return self._parse_response(response)

    def refine_content(self, content: PresentationContent,
                       instruction: str = "Improve the content quality, make it more professional and engaging") -> PresentationContent:
        """优化已有内容"""
        content_json = json.dumps(content.to_dict(), indent=2, ensure_ascii=False)

        user_message = f"""Please refine the following presentation content.

Instruction: {instruction}

Current content:
{content_json}

Return the refined content as JSON in the same format."""

        response = self._call_api(user_message)
        return self._parse_response(response)
