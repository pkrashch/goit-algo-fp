import heapq

def dijkstra(graph, start):
    """
    Implementation of Dijkstra's algorithm using a binary heap (priority queue).
    """
    # Initialize distances to all nodes as infinity
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    
    # Priority queue (binary heap) to store (distance, node) tuples
    priority_queue = [(0, start)]
    
    while priority_queue:
        # Extract the node with the minimum distance (O(log N))
        current_distance, current_node = heapq.heappop(priority_queue)
        
        # If the extracted distance is greater than the already found shortest distance, skip it
        if current_distance > distances[current_node]:
            continue
            
        # Explore neighbors of the current node
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            
            # Relaxation step: if a shorter path to the neighbor is found
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                # Push the updated distance into the heap (O(log N))
                heapq.heappush(priority_queue, (distance, neighbor))
                
    return distances

# =======================================================
# EXECUTION AND GRAPH CREATION
# =======================================================
if __name__ == "__main__":
    # Define a weighted graph (adjacency list)
    # This represents a simple transport network
    transport_network = {
        'Center': {'Station': 10, 'Park': 8, 'Museum': 5},
        'Station': {'Center': 10, 'University': 7, 'Park': 2},
        'Park': {'Center': 8, 'Station': 2, 'Library': 4},
        'Museum': {'Center': 5, 'Market': 6},
        'University': {'Station': 7, 'Library': 9},
        'Library': {'Park': 4, 'University': 9, 'Market': 3},
        'Market': {'Museum': 6, 'Library': 3}
    }

    start_point = 'Center'
    print(f"--- Task 3: Dijkstra's Algorithm with Binary Heap ---")
    print(f"Calculating shortest paths from: {start_point}\n")

    # Run the algorithm
    results = dijkstra(transport_network, start_point)

    # Output the results
    print(f"{'Destination':<15} | {'Shortest Distance':<15}")
    print("-" * 35)
    for destination, distance in results.items():
        print(f"{destination:<15} | {distance:<15}")