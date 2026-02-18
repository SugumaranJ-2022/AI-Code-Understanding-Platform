import streamlit as st
import ast

def extract_functions_from_code(code_content):
    """
    Parse Python code and extract unique function names.
    """
    try:
        tree = ast.parse(code_content)
        functions = []

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append(node.name)

        # Remove duplicates while preserving order
        unique_functions = list(dict.fromkeys(functions))
        return unique_functions

    except Exception as e:
        return []


def render_ask_about_code(uploaded_file):
    """
    Render Ask About Code section in dashboard style.
    """
    st.markdown("## 💬 Ask About Code")

    if uploaded_file is not None:
        code_content = uploaded_file.read().decode("utf-8")

        query = st.text_input(
            "Ask something about this file",
            placeholder="Example: list functions"
        )

        if query.lower() == "list functions":
            functions = extract_functions_from_code(code_content)

            if functions:
                st.markdown(f"### 📌 Functions Found ({len(functions)})")

                for func in functions:
                    st.markdown(
                        f"""
                        <div style="
                            background-color:#f0f2f6;
                            padding:8px 15px;
                            margin:5px 0;
                            border-radius:8px;
                            font-weight:500;
                        ">
                        🔹 {func}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
            else:
                st.warning("No functions found in this file.")

        elif query != "":
            st.info("Currently supported command: 'list functions'")
