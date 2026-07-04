"""
GrammarFix Backend - Dynamic Pipeline & Dependency Visualizer
Generates real-time custom token tracking graphs and compiler data flows.
"""
import graphviz
from typing import List, Tuple

class ProjectVisualizer:
    @staticmethod
    def generate_compiler_pipeline() -> graphviz.Digraph:
        """Generates an elegant, non-static pipeline tracking map."""
        dot = graphviz.Digraph(comment='Compiler Execution Pipeline')
        dot.attr(bgcolor='transparent', rankdir='LR')
        dot.attr('node', shape='box', style='filled,rounded', color='#3B82F6', fillcolor='#111827', fontcolor='#F8FAFC', fontname='Inter', fontsize='12')
        dot.attr('edge', color='#7C3AED', arrowsize='0.8')

        # Core operational flow tracking nodes
        dot.node('P1', 'BNF Input Stream')
        dot.node('P2', 'Lark Lexical Parser')
        dot.node('P3', 'Lookahead Scanner')
        dot.node('P4', 'Stratified Transformer')
        dot.node('P5', 'AST Vector Graphic Output')

        dot.edge('P1', 'P2')
        dot.edge('P2', 'P3')
        dot.edge('P3', 'P4')
        dot.edge('P4', 'P5')

        return dot

    @staticmethod
    def generate_dependency_graph(productions: List[Tuple[str, List[str]]] = None) -> graphviz.Digraph:
        """
        Dynamically constructs token-to-token connections based on the raw 
        active rules currently loaded in your frontend workspace canvas.
        """
        dot = graphviz.Digraph(comment='Symbol Token Dependencies')
        dot.attr(bgcolor='transparent')
        dot.attr('node', shape='circle', style='filled', color='#7C3AED', fillcolor='#111827', fontcolor='#F8FAFC', fontname='JetBrains Mono', fontsize='11')
        dot.attr('edge', color='#94A3B8', arrowsize='0.6')

        # Fallback to defaults if parsing metrics fail or are empty
        if not productions:
            productions = [("S", ["if", "E", "then", "S"]), ("S", ["other"])]

        seen_nodes = set()
        
        for lhs, rhs in productions:
            if lhs not in seen_nodes:
                dot.node(lhs, lhs, color='#3B82F6') # Color variable targets electric blue
                seen_nodes.add(lhs)
                
            for symbol in rhs:
                if symbol not in seen_nodes:
                    # Give terminal keywords an orange focus accent line
                    node_color = '#F59E0B' if symbol in ['if', 'then', 'else', 'other'] else '#7C3AED'
                    dot.node(symbol, symbol, color=node_color)
                    seen_nodes.add(symbol)
                
                # Draw the structural derivation link
                dot.edge(lhs, symbol)

        return dot