# Search Algorithms in Python

A public-repo-ready Python reference implementation of classic uninformed search algorithms:

- Breadth-First Search (BFS)
- Uniform-Cost Search (UCS)
- Depth-First Search (DFS)
- Depth-Limited Search (DLS)
- Iterative Deepening Search (IDS)
- Bidirectional Search

These implementations are written for readability, teaching, and adaptation. Each file includes heavy inline comments so the code is easy to study, explain, and reuse.

## Repository structure

```text
search-algorithms-python-repo/
├── README.md
├── LICENSE
├── requirements.txt
├── search_algorithms.py
└── examples.py
```

## Features

- Clear function-based implementations.
- Type hints for easier editing and tooling.
- Path reconstruction helpers.
- Separate handling for unweighted and weighted graphs.
- Example usage that can be run directly.
- MIT license for public sharing.

## Algorithms included

### 1. Breadth-First Search
Best for finding the shallowest path in an unweighted graph.

### 2. Uniform-Cost Search
Best for weighted graphs when edge costs can vary.

### 3. Depth-First Search
Explores one branch deeply before backtracking.

### 4. Depth-Limited Search
A DFS variant with a maximum allowed depth.

### 5. Iterative Deepening Search
Runs depth-limited search repeatedly with increasing depth limits.

### 6. Bidirectional Search
Searches from both the start and the goal when that model is valid.

## Quick start

### Clone the repository

```bash
git clone https://github.com/your-username/search-algorithms-python-repo.git
cd search-algorithms-python-repo
```

### Run the demo

```bash
python examples.py
```

## Usage example

```python
from search_algorithms import breadth_first_search

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}

path = breadth_first_search(graph, 'A', 'G')
print(path)
```

## Notes for public sharing

- Replace `your-username` in the clone URL with the real GitHub username.
- If a different license is preferred, replace the `LICENSE` file before publishing.
- For directed bidirectional search, add a reverse graph instead of reusing the same adjacency list.

## Suggested GitHub topics

- python
- algorithms
- graph-search
- bfs
- dfs
- artificial-intelligence
- search-algorithms

## Suggested first commit message

```text
Initial public release of Python search algorithm implementations
```
