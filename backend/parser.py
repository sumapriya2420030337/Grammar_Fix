
import re
from typing import Dict, List, Set, Tuple, NamedTuple

class GrammarRules(NamedTuple):
    """Data structure containing structured grammar components."""
    productions: List[Tuple[str, List[str]]]
    terminals: Set[str]
    non_terminals: Set[str]
    is_valid: bool
    error_message: str

class bnfGrammarParser:
    """Parses standard Backus-Naur Form (BNF) context-free grammars."""

    def __init__(self, raw_grammar: str):
        self.raw_grammar: str = raw_grammar
        self.productions: List[Tuple[str, List[str]]] = []
        self.terminals: Set[str] = set()
        self.non_terminals: Set[str] = set()
        self.is_valid: bool = True
        self.error_message: str = ""
        self._parse()

    def _parse(self) -> None:
        """Internal processing method to tokenize and analyze input BNF text."""
        if not self.raw_grammar.strip():
            self.is_valid = False
            self.error_message = "Grammar input cannot be empty."
            return

        lines = [line.strip() for line in self.raw_grammar.split('\n') if line.strip() and not line.strip().startswith('#')]
        
        for line_num, line in enumerate(lines, 1):
            if "->" not in line and "::=" not in line:
                self.is_valid = False
                self.error_message = f"Syntax Error (Line {line_num}): Missing production operator ('->' or '::=')."
                return

            delimiter = "->" if "->" in line else "::="
            parts = line.split(delimiter, 1)
            lhs = parts[0].strip()
            rhs_raw = parts[1].strip()

            if not lhs:
                self.is_valid = False
                self.error_message = f"Syntax Error (Line {line_num}): Left-hand side identifier missing."
                return

            self.non_terminals.add(lhs)
            
            # Split alternatives separated by '|'
            alternatives = [alt.strip() for alt in rhs_raw.split('|')]
            for alt in alternatives:
                tokens = [tok.strip() for tok in alt.split() if tok.strip()]
                if not tokens:
                    tokens = ["ε"] # Epsilon empty production handling
                self.productions.append((lhs, tokens))

        # Extract terminals vs non-terminals safely
        for _, rhs in self.productions:
            for token in rhs:
                if token not in self.non_terminals and token != "ε":
                    # Simple heuristic: lowercase, symbols, or explicit keywords are terminals
                    if token.islower() or not token.isalnum() or token in ["if", "then", "else"]:
                        self.terminals.add(token)
                    else:
                        self.non_terminals.add(token)

    def get_components(self) -> GrammarRules:
        """Returns the fully validated and categorized structural components of the grammar."""
        return GrammarRules(
            productions=self.productions,
            terminals=self.terminals,
            non_terminals=self.non_terminals,
            is_valid=self.is_valid,
            error_message=self.error_message
        )