import streamlit as st
import ast
import networkx as nx
import matplotlib.pyplot as plt
from openai import OpenAI

client = OpenAI(api_key="sk-xxxxx")  # Replace with your key


st.set_page_config(
    page_title="AI Code Understanding Platform",
    page_icon="🧠",
    layout="wide"
)

if "theme" not in st.session_state:
    st.session_state.theme = "Light"

theme = st.sidebar.radio(
    "🎨 Theme",
    ["Dark", "Light"],
    index=0 if st.session_state.theme == "Dark" else 1
)

st.session_state.theme = theme

if theme == "Dark":
    bg, card, text, border = "#0f172a", "#1e293b", "#ffffff", "#334155"
else:
    bg, card, text, border = "#f8fafc", "#ffffff", "#0f172a", "#cbd5e1"


st.markdown(f"""
<style>
.stApp {{background-color:{bg}; color:{text};}}

.header {{
    padding:20px;
    border-radius:12px;
    background:linear-gradient(90deg,#2563eb,#38bdf8);
    color:white;
    text-align:center;
    font-size:28px;
    font-weight:bold;
    margin-bottom:20px;
}}

.subheader {{
    text-align:center;
    margin-bottom:20px;
}}

.card {{
    background:{card};
    padding:18px;
    border-radius:12px;
    margin-bottom:15px;
    border:1px solid {border};
}}

.footer {{
    text-align:center;
    margin-top:40px;
    padding:15px;
    font-size:14px;
    color:gray;
    border-top:1px solid {border};
}}
</style>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="header">🧠 AI Code Understanding Platform <br> Developed by <b>Sugumaran J</b> <br> Full Stack Developer</div>',
    unsafe_allow_html=True
)


uploaded_file = st.sidebar.file_uploader(
    "📂 Upload Python File",
    type=["py"]
)

def analyze_code(code):
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        st.error(f"Syntax Error: {e}")
        return [], [], [], []

    functions, classes, imports, calls = [], [], [], []

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            functions.append(node.name)
            for child in ast.walk(node):
                if isinstance(child, ast.Call) and isinstance(child.func, ast.Name):
                    calls.append((node.name, child.func.id))

        elif isinstance(node, ast.ClassDef):
            classes.append(node.name)

        elif isinstance(node, ast.Import):
            for name in node.names:
                imports.append(name.name)

        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.append(node.module)

    # remove duplicates
    functions = list(dict.fromkeys(functions))
    classes = list(dict.fromkeys(classes))
    imports = list(dict.fromkeys(imports))

    return functions, classes, imports, calls

def create_dependency_graph(functions, classes, imports, calls):
    G = nx.DiGraph()

    for imp in imports:
        G.add_node(imp, type="import")

    for cls in classes:
        G.add_node(cls, type="class")

    for func in functions:
        G.add_node(func, type="function")

    for caller, callee in calls:
        if callee not in G.nodes:
            G.add_node(callee, type="external")
        G.add_edge(caller, callee)

    return G


def draw_graph(G):
    plt.figure(figsize=(10, 7))

    colors = []
    for node in G.nodes(data=True):
        t = node[1].get("type")
        colors.append(
            "#ef4444" if t == "import"
            else "#3b82f6" if t == "class"
            else "#22c55e" if t == "function"
            else "#9ca3af"
        )

    pos = nx.spring_layout(G, k=0.8, seed=42)
    nx.draw_networkx_nodes(G, pos, node_color=colors, node_size=2400)
    nx.draw_networkx_edges(G, pos, arrows=True)
    nx.draw_networkx_labels(G, pos, font_size=9)
    plt.axis("off")

    st.pyplot(plt)
    plt.clf()


def ai_explain_code(code):
    prompt = f"Explain this Python code simply:\n{code}"
    r = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return r.choices[0].message.content


def ai_function_docs(code, functions):
    prompt = f"Document each function clearly.\nFunctions: {functions}\nCode:\n{code}"
    r = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return r.choices[0].message.content


def ai_generate_readme(code):
    prompt = f"Generate a professional README for this Python project:\n{code}"
    r = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return r.choices[0].message.content



if uploaded_file:

    code = uploaded_file.read().decode("utf-8")
    functions, classes, imports, calls = analyze_code(code)

    # METRICS
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("📦 Imports", len(imports))
    c2.metric("🏗 Classes", len(classes))
    c3.metric("⚙ Functions", len(functions))
    c4.metric("🔗 Dependencies", len(calls))

    st.divider()

    # STRUCTURE CARDS
    a, b, c = st.columns(3)

    with a:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📦 Imports")
        st.write(imports or "None")
        st.markdown('</div>', unsafe_allow_html=True)

    with b:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🏗 Classes")
        st.write(classes or "None")
        st.markdown('</div>', unsafe_allow_html=True)

    with c:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("⚙ Functions")
        st.write(functions or "None")
        st.markdown('</div>', unsafe_allow_html=True)

    # GRAPH
    st.subheader("📊 Dependency Graph")
    draw_graph(create_dependency_graph(functions, classes, imports, calls))

    # SMART Q&A
    st.divider()
    st.subheader("💬 Ask About Code")

    q = st.text_input("Ask something about this file")

    if q:
        q = q.lower()

        if "how many function" in q:
            st.success(len(functions))

        elif "how many class" in q:
            st.success(len(classes))

        elif "how many import" in q:
            st.success(len(imports))

        elif "list function" in q:
            st.success(functions)

        elif "list class" in q:
            st.success(classes)

        else:
            st.info("Try: how many functions / list classes")

    # AI PANEL
    st.divider()
    st.subheader("🤖 AI Code Intelligence")

    x, y, z = st.columns(3)

    with x:
        if st.button("Explain Code"):
            with st.spinner("AI analyzing..."):
                st.write(ai_explain_code(code))

    with y:
        if st.button("Function Docs"):
            with st.spinner("Writing docs..."):
                st.write(ai_function_docs(code, functions))

    with z:
        if st.button("Generate README"):
            with st.spinner("Creating README..."):
                readme = ai_generate_readme(code)
                st.download_button("Download README.md", readme, file_name="README.md")
                st.markdown(readme)

else:
    st.info("Upload a Python file from sidebar to begin.")


st.markdown("""
<div class="footer">
© 2026 Sugumaran J | Full Stack Developer <br>
Building scalable, modern and intelligent web applications.
</div>
""", unsafe_allow_html=True)
