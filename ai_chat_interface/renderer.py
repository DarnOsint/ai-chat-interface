"""Render chat messages in various output formats."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .message import Message


class MessageRenderer:
    """Renders a ``Message`` into human-readable output strings.

    Each method returns a formatted string suitable for terminal or
    Markdown display.
    """

    # --- public API ---

    @staticmethod
    def render_text(message: Message) -> str:
        """Render a message as plain text.

        Returns:
            A string like ``"User: Hello"``.
        """
        role = message.role.capitalize()
        return f"{role}: {message.content}"

    @staticmethod
    def render_markdown(message: Message) -> str:
        """Render a message as Markdown.

        Returns:
            A Markdown-formatted string with the role as a bold prefix.
        """
        role = message.role.capitalize()
        lines = [f"**{role}:**", ""]
        if message.content:
            lines.append(message.content)
        if message.has_tool_calls():
            lines.append("")
            for tc in message.tool_calls:
                lines.append(f"- Tool call: `{tc.name}({tc.arguments})`")
        if message.has_tool_results():
            lines.append("")
            for tr in message.tool_results:
                status = "error" if tr.is_error else "ok"
                lines.append(f"- Tool result ({status}): `{tr.content}`")
        return "\n".join(lines)

    @staticmethod
    def render_code(message: Message, language: str = "") -> str:
        """Wrap the message content in a fenced code block.

        Args:
            message: The message to render.
            language: Optional language hint for syntax highlighting.

        Returns:
            A fenced code block string.
        """
        return f"```{language}\n{message.content}\n```"

    @staticmethod
    def render_tool_call(message: Message) -> str:
        """Render tool calls contained in the message.

        Returns:
            A formatted string listing each tool call and its arguments.
        """
        if not message.has_tool_calls():
            return "(no tool calls)"
        parts: list[str] = []
        for tc in message.tool_calls:
            args = ", ".join(f"{k}={v!r}" for k, v in tc.arguments.items())
            parts.append(f"{tc.name}({args})")
        return "\n".join(parts)

    @staticmethod
    def render_thinking(message: Message) -> str:
        """Render the message as an AI thinking/reasoning trace.

        Returns:
            The content wrapped in a ``<thinking>`` block.
        """
        return f"<thinking>\n{message.content}\n</thinking>"
