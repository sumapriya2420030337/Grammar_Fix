"""
GrammarFix Backend - Explanation Engine Module
Provides structured technical breakdowns and conceptual data for the user interface.
"""

from typing import Dict, List, Any

class ExplanationEngine:
    """Provides technical breakdowns for compiler theory and ambiguity resolution."""

    @staticmethod
    def get_cfg_primer() -> Dict[str, Any]:
        """Returns foundational context regarding Context-Free Grammars."""
        return {
            "title": "Context-Free Grammars (CFG)",
            "content": (
                "A Context-Free Grammar is a formal mathematical system used to define the "
                "syntax of programming languages. It consists of a set of production rules "
                "that describe how structural variables (Non-Terminals) expand into sequences "
                "of basic characters or symbols (Terminals)."
            )
        }

    @staticmethod
    def get_dangling_else_breakdown() -> Dict[str, Any]:
        """Returns deep structural insights regarding the classical Dangling Else issue."""
        return {
            "title": "The Dangling Else Dilemma",
            "content": (
                "When an 'else' token is encountered in a nested condition, the parser experiences "
                "a Shift-Reduce Conflict. Under an ambiguous grammar, there are multiple valid paths "
                "on the parsing stack. The parser cannot decide whether to shift the 'else' to the "
                "closest internal 'if' statement, or reduce the outer execution frame. Without hardcoded "
                "disambiguation rules, the language specification remains unsafe."
            )
        }

    @staticmethod
    def get_resolution_mechanics() -> Dict[str, Any]:
        """Explains the mathematical stratification technique used to solve the problem."""
        return {
            "title": "Matched vs Unmatched Resolution",
            "content": (
                "The conflict is resolved by splitting statements into two strict architectural classes:\n\n"
                "1. **Matched_Stmt**: Conditional blocks that are fully closed and balanced. Every single "
                "'if' inside a Matched_Stmt is guaranteed to have a corresponding matching 'else'.\n"
                "2. **Unmatched_Stmt**: Conditional blocks that contain an open-ended branch lacking an 'else'.\n\n"
                "By enforcing that an 'if-then-else' block's inner body must be a closed 'Matched_Stmt', "
                "the grammar mathematically prevents an external 'else' from accidentally shifting into "
                "an internal conditional block."
            )
        }

    @classmethod
    def get_all_explanations(cls) -> List[Dict[str, Any]]:
        """Compiles all individual educational units into a single accessible structure."""
        return [
            cls.get_cfg_primer(),
            cls.get_dangling_else_breakdown(),
            cls.get_resolution_mechanics()
        ]