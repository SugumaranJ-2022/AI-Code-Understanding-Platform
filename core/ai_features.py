from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY_HERE")

def ai_explain_code(code):
    r = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role":"user","content":f"Explain this Python code simply:\n{code}"}]
    )
    return r.choices[0].message.content

def ai_function_docs(code, functions):
    r = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role":"user","content":f"Document each function.\nFunctions:{functions}\nCode:\n{code}"}]
    )
    return r.choices[0].message.content

def ai_generate_readme(code):
    r = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role":"user","content":f"Generate README for project:\n{code}"}]
    )
    return r.choices[0].message.content
