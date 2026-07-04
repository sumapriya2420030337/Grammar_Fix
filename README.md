# GrammarFix 🚀
### AI-Powered Ambiguity Resolver & Compiler Visualization Studio

GrammarFix is a high-performance, local visual diagnostic workbench engineered to identify, profile, and automatically resolve structural shift-reduce ambiguities—specifically the classic **Dangling Else conflict**—within Context-Free Grammars (CFGs). 

By transforming abstract language theory into dynamic, interactive side-by-side parse tree matrices and token dependency networks, GrammarFix bridges the gap between formal compiler engineering metrics and intuitive visual analysis.

---

## 🌌 Key Architectural Features

* **Real-Time Lexical & Syntax Profiling:** Normalizes multi-line Backus-Naur Form (BNF) inputs, tracking production rules, terminals, and non-terminals on the fly.
* **Context-Aware Lookahead Heuristics:** Employs an independent per-variable scanning algorithm that isolates true structural ambiguities in linear time $\mathcal{O}(N)$ without flagging false positives in pre-stratified clean grammars.
* **Automated Stratification Engine:** Automatically transforms ambiguous conditional specifications into clean, deterministic, multi-layered grammars utilizing the textbook `Matched_Stmt` and `Unmatched_Stmt` structural separation model.
* **Dynamic Generation Comparison Matrix:** Generates live, side-by-side concrete parse trees via **Graphviz** to demonstrate conflicting derivation tracks alongside the single, unique path forced by stratified rules.
* **Symbol Dependency Token Networks:** Leverages **NetworkX** to map internal terminal and variable interactions, revealing hidden recursive loops and unreachable tokens.
* **Sleek Glassmorphic Dark UI:** Built entirely using low-latency, cloud-free local tools with a customized deep slate and electric blue workspace theme designed for high-end product presentations.

---

## 🛠️ High-Performance Tech Stack

* **Core Runtime:** Python 3.14
* **UI Interface Workspace:** Streamlit
* **Lexical Parser Toolkit:** Lark (Earley/LALR(1) sequence evaluation)
* **Vector Graphic Render Engine:** Graphviz (DOT language compilation)
* **Graph Network Analytics:** NetworkX
* **Telemetry Data Visualizations:** Matplotlib

---

## 📂 Project Repository Directory Tree

```text
GrammarFix_/
├── .gitignore                   # Prevents staging temporary python byte-code/caches
├── app.py                       # Main application entry point, session state, & tab layout views
├── make_ppt.py                  # Standalone automation script to compile presentation deck
├── requirements.txt             # Pin-point local dependency package versions
├── backend/
│   ├── __init__.py
│   ├── ambiguity.py             # AmbiguityDetector Engine (Profiles shift-reduce boundary conflicts)
│   ├── parser.py                # bnfGrammarParser Layer (Strips, sanitizes, & maps formal tokens)
│   ├── rewriter.py              # Transformation Engine (Compiles Matched/Unmatched rule roadmaps)
│   ├── samples.py               # Pre-loaded nested conditional test cases for laboratory profiling
│   ├── tree_generator.py        # Dynamic TreeGenerator (Compiles SVG tree topologies in real time)
│   ├── utils.py                 # Core utility logic & text framework sanitization
│   └── visualizer.py            # ProjectVisualizer Module (Plots structural pipelines & token dependency maps)
└── assets/                      # Application identity graphic assets
🚀 Installation & Local Deployment
1. Prerequisites
Ensure you have Python 3.x and Graphviz installed on your system path.

Windows: Install Graphviz via choco install graphviz or download directly from the official site and add it to your System Environment Variables.

Mac: brew install graphviz

Linux: sudo apt-get install graphviz

2. Clone and Setup Environment
Navigate to your project root folder and install your dependency stack:

Bash
pip install -r requirements.txt
3. Clear Caches and Launch the Studio
To guarantee Python ignores older compiled byte-code or cached state loops during hot-reloads, run the application using the zero-cache execution flag:

Bash
python -B -m streamlit run app.py
Open your web browser and navigate to the local studio viewport at http://localhost:8501.

⚙️ Core Engineering Hurdles Mitigated
During development, several platform-specific edge cases were successfully re-engineered to ensure absolute production stability:

Streamlit State Caching Trap Overwritten: Streamlit naturally caches raw input widgets to preserve frame rate, which initially broke the capability to load pre-configured packages from the Test Laboratory. Input frames were completely decoupled from background session state definitions, allowing single-click workspace injections.

Non-Deterministic Key Defeat: Dynamic elements generated via Python's built-in hash() seeding rules triggered sudden runtime key collisions across viewports due to randomized hash seeds. The interface tracking pipeline was refactored to anchor components via explicit string literals combined with loop index tracking (key="text_area_orig_stable_view").

Robust Structural Signature Filtering: The ambiguity detector was upgraded with structural exclusion filters. By bypassing tokens already evaluated as Matched or Unmatched, the studio prevents lookahead tracking false positives and flawlessly registers pre-stratified inputs as UNAMBIGUOUS.

📤 Production File Export
Finalized, unambiguous Backus-Naur Form configurations can be downloaded directly from the Grammar Rewrite interface. Clicking the integrated download button actions compiles your active stable structural spec into a clean, text-editor readable .txt payload with no interface delay.

📋 Sample Workspace Testing Target
To verify your compiler visualizer engine immediately, paste the following standard ambiguous input format into your active workspace panel:

Plaintext
S -> if E then S | if E then S else S | other
Watch the telemetry indicators instantly flag an active conflict, load the comparative parse tracks, and trace the compiler execution pipeline dynamically!
