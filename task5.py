import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class Node:
    """Class representing a node in the tree with color storage for traversal visualization."""
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """Recursively adds edges and nodes to the NetworkX graph for visualization."""
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def draw_tree(tree_root, title="Tree Traversal"):
    """Configures the NetworkX graph and prepares the plot (without showing it immediately)."""
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.title(title)

def get_color_gradient(step, total_steps):
    """
    Generates a color hex code from dark blue to light blue.
    The earlier the node is visited, the darker the color.
    """
    if total_steps <= 1:
        return "#1230FF"
    
    # Calculate RGB intensity: from dark (#1230FF) to light (#12E0FF)
    intensity = int(48 + (180 * (step / (total_steps - 1))))
    return f'#12{intensity:02x}ff'

# =======================================================
# TASK 5: DFS and BFS ALGORITHMS
# =======================================================

def dfs_visualize(root):
    """
    Depth-First Search (DFS) implementation using a STACK (LIFO).
    Updates node colors based on the order of discovery.
    """
    if not root:
        return
    
    stack = [root]
    visited_order = []
    
    while stack:
        node = stack.pop()  # Standard stack behavior (LIFO)
        if node not in visited_order:
            visited_order.append(node)
            # Push right child first to ensure left child is processed first
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
            
    # Apply the color gradient based on visit sequence
    for i, node in enumerate(visited_order):
        node.color = get_color_gradient(i, len(visited_order))
    
    draw_tree(root, title="DFS Traversal (Stack-based)")

def bfs_visualize(root):
    """
    Breadth-First Search (BFS) implementation using a QUEUE (FIFO).
    Updates node colors based on the order of discovery.
    """
    if not root:
        return
    
    queue = deque([root])  # Standard queue behavior (FIFO)
    visited_order = []
    
    while queue:
        node = queue.popleft()
        if node not in visited_order:
            visited_order.append(node)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
            
    # Apply the color gradient based on visit sequence
    for i, node in enumerate(visited_order):
        node.color = get_color_gradient(i, len(visited_order))
        
    draw_tree(root, title="BFS Traversal (Queue-based)")

# =======================================================
# HELPER TO BUILD HEAP TREE
# =======================================================

def build_heap_tree(heap_list):
    """Converts a flat list (heap array) into a linked Node structure."""
    if not heap_list:
        return None
    nodes = [Node(key) for key in heap_list]
    for i in range(len(nodes)):
        l, r = 2 * i + 1, 2 * i + 2
        if l < len(nodes):
            nodes[i].left = nodes[l]
        if r < len(nodes):
            nodes[i].right = nodes[r]
    return nodes[0]

# =======================================================
# MAIN EXECUTION
# =======================================================

if __name__ == "__main__":
    # Test data: binary heap represented as an array
    data = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110]
    
    # 1. Visualize DFS
    root_dfs = build_heap_tree(data)
    dfs_visualize(root_dfs)
    
    # 2. Visualize BFS
    root_bfs = build_heap_tree(data)
    bfs_visualize(root_bfs)
    
    # 3. Show both windows simultaneously
    print("Opening visualization windows...")
    plt.show()