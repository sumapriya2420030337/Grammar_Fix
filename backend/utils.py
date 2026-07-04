"""
GrammarFix Backend - Utilities & Error Handling Module
Provides string sanitization, token tracking, and structured visual error handling.
"""

import re
from typing import List, Tuple, Optional

class GrammarValidationError(Exception):
    """Custom exception raised when processing fundamentally broken grammar constructs."""
    def __init__(self, message: str, line_number: Optional[int] = None):
        super().__init__(message)
        self.message = message
        self.line_number = line_number

class CompilerUtils:
    """Helper utilities for text preprocessing and structural grammar sanitization."""

    @staticmethod
    def sanitize_input_text(raw_text: str) -> str:
        """
        Cleans up raw input data by striping trailing spaces and removing dangerous hidden chars.
        """
        if not raw_text:
            return ""
        # Remove carriage returns, trim lines, preserve explicit structure
        lines = [line.strip() for line in raw_text.splitlines()]
        return "\n".join([line for line in lines if line])

    @staticmethod
    def extract_tokens_from_rhs(rhs_str: str) -> List[str]:
        """
        Splits a right-hand-side production rule string into discrete token strings.
        """
        # Split by whitespace, ignoring duplicate spacing gaps
        return [token.strip() for token in re.split(r'\s+', rhs_str) if token.strip()]

    @staticmethod
    def format_production_tuple(lhs: str, rhs_tokens: List[str]) -> str:
        """
        Formats internal representation back to standard, clean BNF text lines.
        """
        return f"{lhs} -> {' '.join(rhs_tokens)}"