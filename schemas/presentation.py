from typing import Any, Literal

from pydantic import BaseModel, Field


class Slide(BaseModel):
    title: str = Field(min_length=1, max_length=150)

    slide_type: Literal[
        "title",
        "content",
        "image",
        "comparison",
        "chart",
        "table",
        "quote",
        "statistics",
        "conclusion",
    ] = "content"

    content: list[str] = Field(default_factory=list)

    design: dict[str, Any] = Field(default_factory=dict)


class Presentation(BaseModel):
    title: str = Field(min_length=1, max_length=150)

    topic: str = Field(min_length=1, max_length=500)

    template: str = "minimal"

    slides: list[Slide] = Field(min_length=1, max_length=50)
