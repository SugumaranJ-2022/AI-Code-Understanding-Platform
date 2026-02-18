import ast
import streamlit as st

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
                if isinstance(child, ast.Call) and hasattr(child.func, "id"):
                    calls.append((node.name, child.func.id))

        elif isinstance(node, ast.ClassDef):
            classes.append(node.name)

        elif isinstance(node, ast.Import):
            for name in node.names:
                imports.append(name.name)

        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.append(node.module)

    return functions, classes, imports, calls
