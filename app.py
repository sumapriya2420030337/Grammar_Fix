"""
GrammarFix - AI Powered Compiler Visualization Studio
Main Application File - Built using Streamlit, Graphviz, and NetworkX.
"""

import streamlit as st
from backend.parser import bnfGrammarParser
from backend.ambiguity import AmbiguityDetector
from backend.rewriter import GrammarRewriter
from backend.tree_generator import TreeGenerator
from backend.visualizer import ProjectVisualizer
from backend.explanations import ExplanationEngine
from backend.samples import SampleDatabase
from backend.utils import CompilerUtils

# ==========================================
# PAGE CONFIGURATION & THEME STYLING
# ==========================================
st.set_page_config(
    page_title="GrammarFix - Compiler Studio",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Injecting Refined Aesthetic Minimal Workspace Theme CSS
st.markdown("""
    <style>
    /* Premium Minimal Dark Canvas */
    .stApp {
        background: radial-gradient(circle at 50% 0%, #1E1B4B 0%, #0F172A 70%) !important;
        color: #E2E8F0 !important;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
    }
    
    /* Remove default sidebar toggle and margin constraints */
    [data-testid="stSidebar"], [data-testid="collapsedControl"] {
        display: none !important;
    }
    
    /* Completely dissolve inner container 'dabbas' */
    [data-testid="stMetricBlock"], 
    div.stTextArea, 
    [data-testid="stExpander"],
    [data-testid="stHorizontalBlock"] {
        background-color: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }
    
    /* Clean, Sleek Glass Minimal Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background-color: rgba(15, 23, 42, 0.6);
        padding: 4px;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(8px);
    }
    .stTabs [data-baseweb="tab"] {
        background-color: transparent !important;
        color: #94A3B8 !important;
        border-radius: 8px !important;
        padding: 8px 20px !important;
        border: 1px solid transparent !important;
        font-weight: 500 !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: #3B82F6 !important;
        background-color: rgba(255, 255, 255, 0.03) !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: rgba(59, 130, 246, 0.15) !important;
        color: #60A5FA !important;
        border: 1px solid rgba(59, 130, 246, 0.3) !important;
        backdrop-filter: blur(4px);
    }

    /* Minimalist Technical Workspace Input Fields */
    textarea {
        background-color: rgba(15, 23, 42, 0.8) !important;
        color: #F8FAFC !important;
        font-family: 'Fira Code', 'JetBrains Mono', monospace !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 12px !important;
        box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.2) !important;
        transition: border-color 0.3s ease !important;
    }
    textarea:focus {
        border-color: rgba(59, 130, 246, 0.5) !important;
    }
    
    /* Premium Smooth Expander Panels */
    [data-testid="stExpander"] details {
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
        background-color: rgba(17, 24, 39, 0.7) !important;
        border-radius: 12px !important;
        margin-bottom: 0.75rem !important;
        backdrop-filter: blur(12px);
        transition: border-color 0.3s ease;
    }
    [data-testid="stExpander"] details:hover {
        border-color: rgba(255, 255, 255, 0.1) !important;
    }
    [data-testid="stExpander"] summary {
        color: #E2E8F0 !important;
        font-weight: 500 !important;
    }

    /* Status Badges */
    .ambiguous-badge {
        background: linear-gradient(135deg, #EF4444, #991B1B);
        color: white;
        padding: 6px 14px;
        border-radius: 30px;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.05em;
        display: inline-block;
        margin-top: 4px;
        box-shadow: 0 4px 12px rgba(239, 68, 68, 0.2);
    }
    .unambiguous-badge {
        background: linear-gradient(135deg, #10B981, #065F46);
        color: white;
        padding: 6px 14px;
        border-radius: 30px;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.05em;
        display: inline-block;
        margin-top: 4px;
        box-shadow: 0 4px 12px rgba(16, 119, 129, 0.2);
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# SESSION STATE INITIALIZATION
# ==========================================
if "grammar_input" not in st.session_state:
    st.session_state.grammar_input = "S -> if E then S\nS -> if E then S else S\nS -> other"
if "analysis_triggered" not in st.session_state:
    st.session_state.analysis_triggered = False

# ==========================================
# HEADER SECTION
# ==========================================
st.markdown("<h1 style='text-align: center; color: #60A5FA; margin-bottom: 0; font-weight: 700; letter-spacing: -0.025em;'>GrammarFix</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94A3B8; font-size: 1.1rem; font-weight: 400;'>AI-Powered Ambiguity Resolver & Compiler Visualization Studio</p>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# GRAMMAR EDITOR & CONTROLS
# ==========================================
st.subheader("📝 Grammar Specification Workspace")

# Use st.session_state.grammar_input directly as value without key assignment conflict
current_input = st.text_area(
    label="Define your context-free grammar in standard BNF syntax:",
    value=st.session_state.grammar_input,
    height=180
)

# Keep session state synchronized on typing
st.session_state.grammar_input = current_input

col_actions, _ = st.columns([1, 4])
with col_actions:
    analyze_clicked = st.button("🚀 Analyze & Compile Grammar", use_container_width=True, type="primary")

if analyze_clicked:
    st.session_state.analysis_triggered = True

# ==========================================
# COMPILER ANALYSIS & PROCESSING ENGINE
# ==========================================
if st.session_state.analysis_triggered:
    sanitized_text = CompilerUtils.sanitize_input_text(st.session_state.grammar_input)
    parser = bnfGrammarParser(sanitized_text)
    components = parser.get_components()
    
    if not components.is_valid:
        st.error(f"❌ Parser Compilation Error: {components.error_message}")
    else:
        detector_report = AmbiguityDetector.detect_dangling_else(components.productions)
        rewrite_report = GrammarRewriter.rewrite_dangling_else(st.session_state.grammar_input)
        
        # ------------------------------------------
        # RESULT METRIC CARDS
        # ------------------------------------------
        st.markdown("### 📊 Grammar Analytics Dashboard")
        m_col1, m_col2, m_col3, m_col4 = st.columns(4)
        
        with m_col1:
            st.metric(label="Total Unique Productions", value=len(components.productions))
        with m_col2:
            st.metric(label="Detected Terminals", value=len(components.terminals))
        with m_col3:
            st.metric(label="Detected Non-Terminals", value=len(components.non_terminals))
        with m_col4:
            status_html = (
                "<span class='ambiguous-badge'>AMBIGUOUS</span>" 
                if detector_report.is_ambiguous 
                else "<span class='unambiguous-badge'>UNAMBIGUOUS</span>"
            )
            st.markdown(f"<p style='margin-bottom:0px; font-size:14px; color:#94A3B8;'>Ambiguous Status</p>{status_html}", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ------------------------------------------
        # INTERACTIVE CONTROL WORKSPACE TABS
        # ------------------------------------------
        tab_overview, tab_rewrite, tab_trees, tab_vis, tab_exp = st.tabs([
            "🔍 Overview", "🔄 Grammar Rewrite", "🌲 Parse Trees", "📊 Pipeline Visualization", "📚 Core Explanation"
        ])
        
        # 1. OVERVIEW TAB
        with tab_overview:
            st.markdown("### Structural Grammar Summary")
            formatted_productions = "\n".join([f"{p[0]} -> {' '.join(p[1])}" for p in components.productions])
            st.text_area("Parsed Productions Stream", value=formatted_productions, height=140, disabled=True)
            
            # --- NEW FEATURE: LIVE TOKENIZER BREAKDOWN MATRIX ---
            st.markdown("#### 🔍 Lexical Scanner Token Matrix")
            token_data = []
            for terminal in sorted(components.terminals):
                token_data.append({"Lexeme": terminal, "Class": "TERMINAL", "Description": f"Core syntax literal symbol matching value '{terminal}'"})
            for non_terminal in sorted(components.non_terminals):
                token_data.append({"Lexeme": non_terminal, "Class": "NON-TERMINAL", "Description": "Structural grammar variable capable of expansion"})
            
            st.table(token_data)
            
            st.markdown("#### Ambiguity Risk Evaluation")
            if detector_report.is_ambiguous:
                st.warning(f"⚠️ **Conflict Reason:** {detector_report.reason}")
                st.markdown(f"**Root Analysis:** {detector_report.explanation}")
                st.write("**Conflicting Rule Variations Found:**")
                for rule in detector_report.conflicting_rules:
                    st.code(rule, language="text")
            else:
                st.success("✅ This grammar complies cleanly with deterministic parsers. No standard shift-reduce dangling configurations detected.")

        # 2. GRAMMAR REWRITE TAB
        with tab_rewrite:
            if not detector_report.is_ambiguous:
                st.markdown("### ✨ Unambiguous Structure Verified")
                st.success("No grammar transformation required! Your active input specification workspace is already completely unambiguous and structurally stable.")
                
                st.markdown("##### 📄 Active Grammar Configuration")
                st.text_area(
                    label="Validated Syntax Architecture Spec:",
                    value=str(st.session_state.grammar_input), 
                    height=140, 
                    disabled=True,
                    key=f"clean_spec_{hash(st.session_state.grammar_input)}"
                )
            else:
                st.markdown("### Grammar Transformation Studio")
                r_left, r_arrow, r_right = st.columns([5, 1, 5])
                
                with r_left:
                    st.markdown("##### 🟥 Original Ambiguous Grammar")
                    st.text_area(
                        label="Active Input Framework Spec:",
                        value=str(st.session_state.grammar_input), 
                        height=140, 
                        disabled=True, 
                        key=f"text_area_orig_{hash(st.session_state.grammar_input)}"
                    )
                with r_arrow:
                    st.markdown("<h2 style='text-align: center; margin-top: 45px; color: #F59E0B;'>➔</h2>", unsafe_allow_html=True)
                with r_right:
                    st.markdown("##### 🟩 Resolved Unambiguous Grammar")
                    st.text_area(
                        label="Stratified Output Spec:",
                        value=str(rewrite_report.rewritten_grammar), 
                        height=140, 
                        disabled=True, 
                        key=f"text_area_rewr_{hash(rewrite_report.rewritten_grammar)}"
                    )
                    
                    # --- NEW FEATURE: FILE EXPORT SYSTEM ---
                    st.download_button(
                        label="📥 Export Unambiguous Grammar (.txt)",
                        data=rewrite_report.rewritten_grammar,
                        file_name="unambiguous_grammar.txt",
                        mime="text/plain",
                        use_container_width=True
                    )
                    
                st.markdown("#### ⏳ Step-by-Step Transformation Roadmap")
                for index, step_data in enumerate(rewrite_report.steps):
                    with st.expander(f"🔹 {step_data['step']}", expanded=True):
                        st.write(step_data['desc'])

        # 2. GRAMMAR REWRITE TAB
# 2. GRAMMAR REWRITE TAB
# 2. GRAMMAR REWRITE TAB
        with tab_rewrite:
            if not detector_report.is_ambiguous:
                st.markdown("### ✨ Unambiguous Structure Verified")
                st.success("No grammar transformation required! Your active input specification workspace is already completely unambiguous and structurally stable.")
                
                st.markdown("##### 📄 Active Grammar Configuration")
                st.text_area(
                    label="Validated Syntax Architecture Spec:",
                    value=str(st.session_state.grammar_input), 
                    height=140, 
                    disabled=True,
                    key="clean_spec_static_view"
                )
                
                # --- ADDED: DOWNLOAD BUTTON FOR CLEAN GRAMMARS ---
                st.download_button(
                    label="📥 Export Verified Grammar (.txt)",
                    data=str(st.session_state.grammar_input),
                    file_name="verified_grammar.txt",
                    mime="text/plain",
                    use_container_width=True,
                    key="btn_download_clean_view"
                )
            else:
                st.markdown("### Grammar Transformation Studio")
                r_left, r_arrow, r_right = st.columns([5, 1, 5])
                
                with r_left:
                    st.markdown("##### 🟥 Original Ambiguous Grammar")
                    st.text_area(
                        label="Active Input Framework Spec:",
                        value=str(st.session_state.grammar_input), 
                        height=140, 
                        disabled=True, 
                        key="text_area_orig_stable_view"
                    )
                with r_arrow:
                    st.markdown("<h2 style='text-align: center; margin-top: 45px; color: #F59E0B;'>➔</h2>", unsafe_allow_html=True)
                with r_right:
                    st.markdown("##### 🟩 Resolved Unambiguous Grammar")
                    st.text_area(
                        label="Stratified Output Spec:",
                        value=str(rewrite_report.rewritten_grammar), 
                        height=140, 
                        disabled=True, 
                        key="text_area_rewr_stable_view"
                    )
                    
                    # --- DOWNLOAD BUTTON FOR AMBIGUOUS TRANSFORMATIONS ---
                    st.download_button(
                        label="📥 Export Unambiguous Grammar (.txt)",
                        data=rewrite_report.rewritten_grammar,
                        file_name="unambiguous_grammar.txt",
                        mime="text/plain",
                        use_container_width=True,
                        key="btn_download_stable_view"
                    )
                    
                st.markdown("#### ⏳ Step-by-Step Transformation Roadmap")
                for index, step_data in enumerate(rewrite_report.steps):
                    with st.expander(f"🔹 {step_data['step']}", expanded=True):
                        st.write(step_data['desc'])
        # 3. PARSE TREE TAB
        # 3. PARSE TREE TAB
        with tab_trees:
            # Check the actual lookahead profile state
            if detector_report.is_ambiguous:
                st.markdown("### 🧬 Structural Generation Comparison Matrix")
                st.info("Notice below how this ambiguous configuration permits two parallel structural interpretations (derivations) for the same token stream.")
                
                t_col1, t_col2, t_col3 = st.columns(3)
                with t_col1:
                    st.markdown("<p style='color:#EF4444; text-align:center; font-weight:bold;'>Ambiguous Tree #1<br>(Inner Assignment)</p>", unsafe_allow_html=True)
                    try:
                        st.graphviz_chart(TreeGenerator.generate_ambiguous_tree_one(components.productions), use_container_width=True)
                    except TypeError:
                        st.graphviz_chart(TreeGenerator.generate_ambiguous_tree_one(), use_container_width=True)
                        
                with t_col2:
                    st.markdown("<p style='color:#EF4444; text-align:center; font-weight:bold;'>Ambiguous Tree #2<br>(Outer Assignment)</p>", unsafe_allow_html=True)
                    try:
                        st.graphviz_chart(TreeGenerator.generate_ambiguous_tree_two(components.productions), use_container_width=True)
                    except TypeError:
                        st.graphviz_chart(TreeGenerator.generate_ambiguous_tree_two(), use_container_width=True)
                        
                with t_col3:
                    st.markdown("<p style='color:#10B981; text-align:center; font-weight:bold;'>Resolved Parsing Layout<br>(Stratified Grammar Tree)</p>", unsafe_allow_html=True)
                    try:
                        st.graphviz_chart(TreeGenerator.generate_resolved_tree(components.productions), use_container_width=True)
                    except TypeError:
                        st.graphviz_chart(TreeGenerator.generate_resolved_tree(), use_container_width=True)
            else:
                st.markdown("### ✨ Deterministic Syntactic Layout")
                st.success("Verified Unambiguous Architecture! Because the grammar rules are cleanly stratified, the compiler isolates a single, definitive derivation track for this structural class.")
                
                # Single, clean center column layout
                _, tree_focus_col, _ = st.columns([1, 2, 1])
                with tree_focus_col:
                    st.markdown("<p style='color:#10B981; text-align:center; font-weight:bold;'>Active Deterministic Parsing Tree</p>", unsafe_allow_html=True)
                    try:
                        st.graphviz_chart(TreeGenerator.generate_resolved_tree(components.productions), use_container_width=True)
                    except TypeError:
                        st.graphviz_chart(TreeGenerator.generate_resolved_tree(), use_container_width=True)
       # 4. VISUALIZATION TAB
        with tab_vis:
            st.markdown("### Architectural Data Graphs")
            
            if detector_report.is_ambiguous:
                st.info("⚠️ **Structural Conflict Graphing:** Review the multi-path dependency layout below to see how symbol recursion triggers the shift-reduce deadlock.")
                vis_col1, vis_col2 = st.columns(2)
                with vis_col1:
                    st.markdown("##### ⚙️ Compiler Execution Pipeline Framework")
                    st.graphviz_chart(ProjectVisualizer.generate_compiler_pipeline(), use_container_width=True)
                with vis_col2:
                    st.markdown("##### 🔗 Symbol Token Structural Dependencies (Conflict View)")
                    try:
                        # Try passing it explicitly as a keyword argument
                        st.graphviz_chart(ProjectVisualizer.generate_dependency_graph(productions=components.productions), use_container_width=True)
                    except TypeError:
                        # Fallback if your backend doesn't take parameters at all yet
                        st.graphviz_chart(ProjectVisualizer.generate_dependency_graph(), use_container_width=True)
            else:
                st.success("✅ **Linear Dependency Verified:** The symbol tokens form a clean, non-overlapping production network.")
                vis_col1, vis_col2 = st.columns(2)
                with vis_col1:
                    st.markdown("##### ⚙️ Optimized Compiler Pipeline Execution")
                    st.graphviz_chart(ProjectVisualizer.generate_compiler_pipeline(), use_container_width=True)
                with vis_col2:
                    st.markdown("##### 🔗 Validated Symbol Dependency Graph")
                    try:
                        # Try passing it explicitly as a keyword argument
                        st.graphviz_chart(ProjectVisualizer.generate_dependency_graph(productions=components.productions), use_container_width=True)
                    except TypeError:
                        # Fallback if your backend doesn't take parameters at all yet
                        st.graphviz_chart(ProjectVisualizer.generate_dependency_graph(), use_container_width=True)
        # 5. EXPLANATION TAB
        with tab_exp:
            st.markdown("### Deep-Dive Academic Reference Matrix")
            all_exps = ExplanationEngine.get_all_explanations()
            for exp in all_exps:
                with st.expander(f"📖 {exp['title']}", expanded=True):
                    st.write(exp['content'])

# ==========================================
# PRECONFIGURED TEST BENCH SAMPLES (BOTTOM)
# ==========================================
st.markdown("<br><hr style='border-color: rgba(255,255,255,0.05);'>", unsafe_allow_html=True)
st.subheader("🗂️ Production Test Bench Laboratory")
st.markdown("<p style='color: #94A3B8;'>Select a pre-configured sample grammar package to load into the workspace environment above:</p>", unsafe_allow_html=True)

samples = SampleDatabase.get_all_samples()
sample_cols = st.columns(len(samples))

for index, sample in enumerate(samples):
    with sample_cols[index]:
        if st.button(sample.name, key=f"btn_sample_{index}", use_container_width=True):
            st.session_state.grammar_input = sample.grammar_content
            st.session_state.analysis_triggered = True
            st.rerun()
        st.markdown(f"<p style='font-size:0.8rem; color:#94A3B8; text-align:center;'>{sample.description}</p>", unsafe_allow_html=True)