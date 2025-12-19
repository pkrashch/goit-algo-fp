import uuid
import networkx as nx
import matplotlib.pyplot as plt

class Node:
    """Class representing a node in the tree."""
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())  # Unique identifier for each node

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """Helper function to add edges and nodes to the NetworkX graph."""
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

def draw_tree(tree_root):
    """Visualizes the tree using Matplotlib and NetworkX."""
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.title("Binary Heap Visualization")
    plt.show()

# =======================================================
# TASK 4: Function to build a tree from a heap (list)
# =======================================================
def build_heap_tree(heap_list):
    """
    Converts a binary heap (represented as a list) into a linked structure of Node objects.
    """
    if not heap_list:
        return None

    # Create a list of Node objects from the heap elements
    nodes = [Node(key) for key in heap_list]

    # Assign left and right children based on heap index rules:
    # Left child index = 2 * i + 1
    # Right child index = 2 * i + 2
    for i in range(len(nodes)):
        left_index = 2 * i + 1
        right_index = 2 * i + 2

        if left_index < len(nodes):
            nodes[i].left = nodes[left_index]
        
        if right_index < len(nodes):
            nodes[i].right = nodes[right_index]

    # Return the root node of the heap
    return nodes[0]

# =======================================================
# EXECUTION
# =======================================================
if __name__ == "__main__":
    # Example binary heap represented as a list
    heap_array = [1, 3, 5, 7, 9, 11, 13, 15, 17]
    
    # Convert heap list to Node-based tree structure
    heap_root = build_heap_tree(heap_array)
    
    # Visualize
    print(f"Visualizing heap: {heap_array}")
    draw_tree(heap_root)