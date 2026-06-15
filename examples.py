"""Executable examples for the search algorithms module."""

# Import all implemented search functions from the main module.
from search_algorithms import (
    bidirectional_search,
    breadth_first_search,
    depth_first_search,
    depth_limited_search,
    iterative_deepening_search,
    uniform_cost_search,
)

# Define a simple unweighted graph for BFS, DFS, DLS, IDS, and bidirectional search.
UNWEIGHTED_GRAPH = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': [],
}

# Define a weighted graph for uniform-cost search.
WEIGHTED_GRAPH = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 1)],
    'D': [],
    'E': [('G', 1)],
    'F': [],
    'G': [],
}

# Guard the example runner so it only executes when the file is run directly.
if __name__ == '__main__':
    # Run Breadth-First Search and print the discovered path.
    print('BFS:', breadth_first_search(UNWEIGHTED_GRAPH, 'A', 'G'))
    # Run Depth-First Search and print the discovered path.
    print('DFS:', depth_first_search(UNWEIGHTED_GRAPH, 'A', 'G'))
    # Run Depth-Limited Search with a depth limit of 3 and print the result.
    print('DLS:', depth_limited_search(UNWEIGHTED_GRAPH, 'A', 'G', limit=3))
    # Run Iterative Deepening Search up to depth 5 and print the result.
    print('IDS:', iterative_deepening_search(UNWEIGHTED_GRAPH, 'A', 'G', max_depth=5))
    # Run Uniform-Cost Search and print both the best cost and best path.
    print('UCS:', uniform_cost_search(WEIGHTED_GRAPH, 'A', 'G'))
    # Run Bidirectional Search and print the discovered path.
    print('Bidirectional:', bidirectional_search(UNWEIGHTED_GRAPH, 'A', 'G'))
