import networkx as nx
import matplotlib.pyplot as plt
import streamlit as st

def create_dependency_graph(functions, classes, imports, calls):
    G = nx.DiGraph()
    for imp in imports: G.add_node(imp, type="import")
    for cls in classes: G.add_node(cls, type="class")
    for func in functions: G.add_node(func, type="function")
    for caller, callee in calls:
        if callee not in G.nodes:
            G.add_node(callee, type="external")
        G.add_edge(caller, callee)
    return G

def draw_graph(G):
    plt.figure(figsize=(10,7))
    colors=[]
    for node in G.nodes(data=True):
        t=node[1].get("type")
        colors.append(
            "#ef4444" if t=="import"
            else "#3b82f6" if t=="class"
            else "#22c55e" if t=="function"
            else "#9ca3af"
        )
    pos=nx.spring_layout(G,k=0.8,seed=42)
    nx.draw_networkx_nodes(G,pos,node_color=colors,node_size=2400)
    nx.draw_networkx_edges(G,pos,arrows=True)
    nx.draw_networkx_labels(G,pos,font_size=9)
    plt.axis("off")
    st.pyplot(plt)
    plt.clf()
