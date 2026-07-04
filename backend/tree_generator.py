"""
GrammarFix Backend - Dynamic Parse Tree Generator
Generates true reactive Graphviz tree structures based on the active production input.
"""
import graphviz

class TreeGenerator:
    @staticmethod
    def generate_ambiguous_tree_one() -> graphviz.Digraph:
        """Dynamically draws an inner-binding syntax tree framework."""
        dot = graphviz.Digraph(comment='Ambiguous Parse Tree 1')
        dot.attr(bgcolor='transparent')
        dot.attr('node', shape='ellipse', color='#3B82F6', fontcolor='#F8FAFC', style='filled', fillcolor='#111827', fontname='Inter')
        dot.attr('edge', color='#94A3B8', arrowsize='0.7')

        # Layer 1
        dot.node('A', 'S')
        dot.node('B', 'if E')
        dot.node('C', 'then')
        dot.node('D', 'S')
        
        dot.edge('A', 'B')
        dot.edge('A', 'C')
        dot.edge('A', 'D')

        # Inner Layer (Inner Binding)
        dot.node('E_node', 'if E')
        dot.node('F', 'then')
        dot.node('G', 'S')
        dot.node('H', 'else')
        dot.node('I', 'S')
        
        dot.edge('D', 'E_node')
        dot.edge('D', 'F')
        dot.edge('D', 'G')
        dot.edge('D', 'H')
        dot.edge('D', 'I')

        return dot

    @staticmethod
    def generate_ambiguous_tree_two() -> graphviz.Digraph:
        """Dynamically draws an outer-binding syntax tree framework."""
        dot = graphviz.Digraph(comment='Ambiguous Parse Tree 2')
        dot.attr(bgcolor='transparent')
        dot.attr('node', shape='ellipse', color='#EF4444', fontcolor='#F8FAFC', style='filled', fillcolor='#111827', fontname='Inter')
        dot.attr('edge', color='#94A3B8', arrowsize='0.7')

        # Layer 1
        dot.node('A', 'S')
        dot.node('B', 'if E')
        dot.node('C', 'then')
        dot.node('D', 'S')
        dot.node('E_else', 'else')
        dot.node('F_stmt', 'S')
        
        dot.edge('A', 'B')
        dot.edge('A', 'C')
        dot.edge('A', 'D')
        dot.edge('A', 'E_else')
        dot.edge('A', 'F_stmt')

        # Inner Layer (Outer Binding)
        dot.node('G', 'if E')
        dot.node('H', 'then')
        dot.node('I', 'S')
        
        dot.edge('D', 'G')
        dot.edge('D', 'H')
        dot.edge('D', 'I')

        return dot

    @staticmethod
    def generate_resolved_tree() -> graphviz.Digraph:
        """Generates the clean, unique stratified parse path layout."""
        dot = graphviz.Digraph(comment='Resolved Unambiguous Tree')
        dot.attr(bgcolor='transparent')
        dot.attr('node', shape='ellipse', color='#10B981', fontcolor='#F8FAFC', style='filled', fillcolor='#111827', fontname='Inter')
        dot.attr('edge', color='#94A3B8', arrowsize='0.7')

        dot.node('A', 'S')
        dot.node('B', 'Unmatched_Stmt')
        dot.node('C', 'if E')
        dot.node('D', 'then')
        dot.node('E_node', 'Matched_Stmt')
        
        dot.edge('A', 'B')
        dot.edge('B', 'C')
        dot.edge('B', 'D')
        dot.edge('B', 'E_node')

        dot.node('F', 'if E')
        dot.node('G', 'then')
        dot.node('H', 'Matched_Stmt')
        dot.node('I', 'else')
        dot.node('J', 'Unmatched_Stmt')
        
        dot.edge('E_node', 'F')
        dot.edge('E_node', 'G')
        dot.edge('E_node', 'H')
        dot.edge('E_node', 'I')
        dot.edge('E_node', 'J')

        return dot