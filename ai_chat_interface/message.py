"""Message model for AI chat conversations."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Literal

from pydantic import BaseModel, Field


class ToolCall(BaseModel):
    """Represents a tool/function call made by the assistant."""

    id: str = ""
    name: str
    arguments: dict[str, Any] = Field(default_factory=dict)


class ToolResult(BaseModel):
    """Represents the result of a tool/function call."""

    tool_call_id: str = ""
    name: str = ""
    content: Any = None
    is_error: bool = False


class Message(BaseModel):
    """A single message in a chat conversation.

    Attributes:
        role: The role of the message author (system, user, assistant, tool).
        content: The text content of the message.
        tool_calls: Any tool calls made in this message (assistant only).
        tool_results: Results from tool executions (tool role only).
        metadata: Arbitrary metadata attached to the message.
        timestamp: UTC timestamp of when the message was created.
    """

    role: Literal["system", "user", "assistant", "tool"] = "user"
    content: str = ""
    tool_calls: list[ToolCall] = Field(default_factory=list)
    tool_results: list[ToolResult] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    def has_tool_calls(self) -> bool:
        """Check whether this message contains tool calls."""
        return len(self.tool_calls) > 0

    def has_tool_results(self) -> bool:
        """Check whether this message contains tool results."""
        return len(self.tool_results) > 0

    def to_dict(self) -> dict[str, Any]:
        """Serialize to a plain dictionary."""
        return self.model_dump(mode="json")

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Message:
        """Deserialize from a plain dictionary."""
        return cls.model_validate(data)

    def __str__(self) -> str:
        prefix = self.role.capitalize()
        text = self.content[:120] if self.content else "(no content)"
        return f"[{prefix}] {text}"
