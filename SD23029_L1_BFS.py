import streamlit as st

#Display image
st.image("LabReport_BSD2513_#1.jpg", 
         caption="BFS Graph", 
         use_container_width=True)

graph = {
    'A': ['B', 'D'],
    'B': ['C', 'E', 'G'],
    'C': ['A'],
    'D': ['C'],
    'E': ['H'],
    'F': [],
    'G': ['F'],
    'H': ['F', 'G']
}

for node in graph:
    graph[node] = sorted(graph[node])

#BFS
from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    order = []

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.add(node)
            order.append(node)

            for neighbour in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)

    return order

st.title("Breadth-First Search (BFS) Traversal")
st.write("This app performs BFS on the graph using alphabetical ordering.")

start_node = st.text_input("Enter start node:", "A").strip().upper()

if st.button("Run BFS"):
    if start_node in graph:
        result = bfs(graph, start_node)
        st.success("BFS Traversal Order:")
        st.write(" → ".join(result))
    else:
        st.error("Invalid start node. Please enter a letter from A to H.")

st.caption("Lab Report BSD2513 | BFS Traversal Demonstration")