"""
GrammarFix Backend - Sample Programs Database
Stores pre-configured test programs to validate parsing and visualization layouts.
"""

from typing import List, Dict, NamedTuple

class SampleProgram(NamedTuple):
    """Data structure for pre-configured grammar test cases."""
    name: str
    description: str
    grammar_content: str
    expected_status: str

class SampleDatabase:
    """Database containing predefined context-free grammar specimens."""

    @staticmethod
    def get_all_samples() -> List[SampleProgram]:
        """Returns a collection of structured conditional grammar test variants."""
        return [
            SampleProgram(
                name="Standard Ambiguous If-Else",
                description="The classic formulation containing a basic shift-reduce ambiguity pattern.",
                grammar_content=(
                    "S -> if E then S\n"
                    "S -> if E then S else S\n"
                    "S -> other"
                ),
                expected_status="Ambiguous"
            ),
            SampleProgram(
                name="Nested If Variant",
                description="Deeply nested non-terminal sequence testing multi-token depth tracks.",
                grammar_content=(
                    "S -> if E then S\n"
                    "S -> if E then S else S\n"
                    "S -> matching_block\n"
                    "matching_block -> other"
                ),
                expected_status="Ambiguous"
            ),
            SampleProgram(
                name="Pre-Stratified Grammar",
                description="An already structured grammar explicitly split into closed and unclosed paths.",
                grammar_content=(
                    "S -> Matched_Stmt | Unmatched_Stmt\n"
                    "Matched_Stmt -> if E then Matched_Stmt else Matched_Stmt | other\n"
                    "Unmatched_Stmt -> if E then S | if E then Matched_Stmt else Unmatched_Stmt"
                ),
                expected_status="Unambiguous"
            ),
            SampleProgram(
                name="Triple Nested Compound",
                description="Complex compound productions introducing extra non-terminal branches.",
                grammar_content=(
                    "S -> if E then S\n"
                    "S -> if E then S else S\n"
                    "S -> Assignment\n"
                    "Assignment -> id = Expr\n"
                    "Expr -> other"
                ),
                expected_status="Ambiguous"
            ),
            SampleProgram(
                name="Balanced Single Block",
                description="A simple, restricted rule set that only allows closed if-then-else clauses.",
                grammar_content=(
                    "S -> if E then S else S\n"
                    "S -> other"
                ),
                expected_status="Unambiguous"
            )
        ]