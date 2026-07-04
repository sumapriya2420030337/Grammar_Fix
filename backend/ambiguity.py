"""
GrammarFix Backend - Ambiguity Detector Module
Identifies structural shift-reduce conflicts and classic Dangling Else ambiguities in CFGs.
"""

from typing import Dict, List, Set, Tuple, NamedTuple

class AmbiguityReport(NamedTuple):
    """Data structure containing structural analysis of grammar ambiguity."""
    is_ambiguous: bool
    reason: str
    conflicting_rules: List[str]
    explanation: str

class AmbiguityDetector:
    """Analyzes Context-Free Grammars to detect shifts/reduce patterns causing Dangling Else conflicts."""

    @staticmethod
    def detect_dangling_else(productions: List[Tuple[str, List[str]]]) -> AmbiguityReport:
        """
        Inspects production rules to identify matched and unmatched conditional configurations
        belonging to the same left-hand side variable.
        """
        lhs_to_rhs: Dict[str, List[str]] = {}
        for lhs, rhs in productions:
            rhs_str = " ".join(rhs)
            if lhs not in lhs_to_rhs:
                lhs_to_rhs[lhs] = []
            lhs_to_rhs[lhs].append(rhs_str)

        conflicting_rules = []
        is_ambiguous = False

        for lhs, rules in lhs_to_rhs.items():
            # Bypass already stratified/resolved grammar structures
            if "Matched" in lhs or "Unmatched" in lhs:
                continue

            has_short_if = False
            has_long_if = False
            current_var_rules = []

            for rhs_str in rules:
                if "if" in rhs_str and "then" in rhs_str and "else" not in rhs_str:
                    has_short_if = True
                    current_var_rules.append(f"{lhs} -> {rhs_str}")
                
                if "if" in rhs_str and "then" in rhs_str and "else" in rhs_str:
                    has_long_if = True
                    current_var_rules.append(f"{lhs} -> {rhs_str}")

            if has_short_if and has_long_if:
                is_ambiguous = True
                conflicting_rules.extend(current_var_rules)

        if is_ambiguous:
            reason = "Classic 'Dangling Else' structural ambiguity detected."
            explanation = (
                "The grammar permits a single non-terminal variable to produce both an optional "
                "short conditional and a long branching path. When an 'else' token is encountered, "
                "the parser faces an immediate shift-reduce conflict because the grammar rules "
                "themselves do not enforce attachment boundaries."
            )
            return AmbiguityReport(
                is_ambiguous=True,
                reason=reason,
                conflicting_rules=list(set(conflicting_rules)),
                explanation=explanation
            )

        return AmbiguityReport(
            is_ambiguous=False,
            reason="No shift-reduce Dangling Else pattern found.",
            conflicting_rules=[],
            explanation="The conditional branches are cleanly structured across isolated tracking variables."
        )