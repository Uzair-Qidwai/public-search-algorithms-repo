"""Classic uninformed search algorithms in Python.

This module contains readable, heavily commented implementations of:
- Breadth-First Search (BFS)
- Uniform-Cost Search (UCS)
- Depth-First Search (DFS)
- Depth-Limited Search (DLS)
- Iterative Deepening Search (IDS)
- Bidirectional Search
"""

# Import deque for efficient FIFO queue operations used by BFS and bidirectional search.
from collections import deque
# Import heapq for the priority queue needed by uniform-cost search.
import heapq
# Import typing utilities so the public API is easier to understand and edit.
from typing import Any, Deque, Dict, Hashable, Iterable, List, Optional, Set, Tuple

# Define a generic node type alias for readability.
Node = Hashable
# Define the graph type for unweighted adjacency-list graphs.
Graph = Dict[Node, List[Node]]
# Define the weighted graph type where each edge is a (neighbor, cost) pair.
WeightedGraph = Dict[Node, List[Tuple[Node, float]]]


# Define a helper function that rebuilds a path from a parent map.
def reconstruct_path(parent: Dict[Node, Optional[Node]], goal: Node) -> List[Node]:
    # Create an empty list that will collect nodes from goal back to start.
    path: List[Node] = []
    # Start path reconstruction from the goal node.
    current: Optional[Node] = goal
    # Continue until the traversal reaches the start node whose parent is None.
    while current is not None:
        # Append the current node to the backward path.
        path.append(current)
        # Move to the parent of the current node.
        current = parent[current]
    # Reverse the backward path so it runs from start to goal.
    path.reverse()
    # Return the finished forward path.
    return path


# Define Breadth-First Search for unweighted graphs.
def breadth_first_search(graph: Graph, start: Node, goal: Node) -> Optional[List[Node]]:
    # Initialize the BFS queue with the start node.
    queue: Deque[Node] = deque([start])
    # Track visited nodes so each node is processed at most once.
    visited: Set[Node] = {start}
    # Store parent pointers so the final path can be reconstructed.
    parent: Dict[Node, Optional[Node]] = {start: None}

    # Process nodes until the queue becomes empty.
    while queue:
        # Remove and return the next node in FIFO order.
        current = queue.popleft()
        # If the goal has been found, rebuild and return the path.
        if current == goal:
            return reconstruct_path(parent, goal)
        # Iterate over each neighbor of the current node.
        for neighbor in graph.get(current, []):
            # Only process neighbors that have not already been visited.
            if neighbor not in visited:
                # Mark the neighbor as visited immediately when discovered.
                visited.add(neighbor)
                # Record how the neighbor was reached.
                parent[neighbor] = current
                # Add the neighbor to the queue for later expansion.
                queue.append(neighbor)

    # Return None if no path to the goal exists.
    return None


# Define Depth-First Search for unweighted graphs.
def depth_first_search(graph: Graph, start: Node, goal: Node) -> Optional[List[Node]]:
    # Initialize a LIFO stack with the start node.
    stack: List[Node] = [start]
    # Track which nodes have already been fully processed.
    visited: Set[Node] = set()
    # Store parents so a successful path can be rebuilt.
    parent: Dict[Node, Optional[Node]] = {start: None}

    # Continue until there are no nodes left to explore.
    while stack:
        # Pop the most recently added node from the stack.
        current = stack.pop()
        # Skip this node if it was already visited from another branch.
        if current in visited:
            continue
        # Mark the current node as visited now that it is being expanded.
        visited.add(current)
        # If the goal is found, reconstruct and return the path.
        if current == goal:
            return reconstruct_path(parent, goal)
        # Iterate over neighbors in reverse so traversal order feels natural with a stack.
        for neighbor in reversed(graph.get(current, [])):
            # Only add neighbors that have not already been visited.
            if neighbor not in visited:
                # Set the parent only the first time the neighbor is discovered.
                if neighbor not in parent:
                    parent[neighbor] = current
                # Push the neighbor onto the stack for deeper exploration.
                stack.append(neighbor)

    # Return None if the search finishes without finding the goal.
    return None


# Define Depth-Limited Search as a recursive DFS variant.
def depth_limited_search(graph: Graph, start: Node, goal: Node, limit: int) -> Optional[List[Node]]:
    # Initialize the parent map with the start node.
    parent: Dict[Node, Optional[Node]] = {start: None}

    # Define an inner recursive helper that searches up to the remaining depth.
    def dfs(current: Node, depth: int, path_visited: Set[Node]) -> bool:
        # Return True immediately if the goal has been reached.
        if current == goal:
            return True
        # Stop recursion when the depth limit has been reached.
        if depth == limit:
            return False
        # Mark the current node as visited on the current recursive path.
        path_visited.add(current)
        # Explore each outgoing neighbor from the current node.
        for neighbor in graph.get(current, []):
            # Avoid cycles along the active recursive path.
            if neighbor not in path_visited:
                # Record the parent pointer the first time this neighbor is reached.
                if neighbor not in parent:
                    parent[neighbor] = current
                # Recurse one level deeper and stop early if a solution is found.
                if dfs(neighbor, depth + 1, path_visited):
                    return True
        # Remove the node when backtracking so other branches may reuse it.
        path_visited.remove(current)
        # Return False to signal that no solution was found in this branch.
        return False

    # Run the depth-limited recursive search starting at depth zero.
    found = dfs(start, 0, set())
    # If a path was found, rebuild it; otherwise return None.
    return reconstruct_path(parent, goal) if found else None


# Define Iterative Deepening Search by repeatedly calling DLS.
def iterative_deepening_search(graph: Graph, start: Node, goal: Node, max_depth: int) -> Optional[List[Node]]:
    # Try every depth limit from zero up to the requested maximum.
    for limit in range(max_depth + 1):
        # Run a depth-limited search using the current limit.
        result = depth_limited_search(graph, start, goal, limit)
        # Return immediately when a solution is found.
        if result is not None:
            return result
    # Return None if no solution exists within the maximum depth.
    return None


# Define Uniform-Cost Search for weighted graphs with non-negative edge costs.
def uniform_cost_search(weighted_graph: WeightedGraph, start: Node, goal: Node) -> Optional[Tuple[float, List[Node]]]:
    # Initialize the priority queue with a zero-cost entry for the start node.
    priority_queue: List[Tuple[float, Node]] = [(0.0, start)]
    # Track the cheapest known cost to each discovered node.
    best_cost: Dict[Node, float] = {start: 0.0}
    # Store parent pointers for path reconstruction.
    parent: Dict[Node, Optional[Node]] = {start: None}

    # Process frontier nodes in order of lowest cumulative path cost.
    while priority_queue:
        # Pop the node with the currently smallest path cost.
        current_cost, current = heapq.heappop(priority_queue)
        # If the goal is reached, return its optimal cost and path.
        if current == goal:
            return current_cost, reconstruct_path(parent, goal)
        # Ignore stale queue entries that are worse than the best known path.
        if current_cost > best_cost[current]:
            continue
        # Explore each neighbor and edge weight from the current node.
        for neighbor, edge_cost in weighted_graph.get(current, []):
            # Compute the new cumulative cost through the current node.
            new_cost = current_cost + edge_cost
            # Update the node only if this route is better than any previous one.
            if neighbor not in best_cost or new_cost < best_cost[neighbor]:
                # Save the improved cost.
                best_cost[neighbor] = new_cost
                # Update the parent pointer to reflect the better route.
                parent[neighbor] = current
                # Push the improved frontier state into the priority queue.
                heapq.heappush(priority_queue, (new_cost, neighbor))

    # Return None if the goal cannot be reached.
    return None


# Define Bidirectional Search for cases where search from both ends is valid.
def bidirectional_search(graph: Graph, start: Node, goal: Node) -> Optional[List[Node]]:
    # Handle the trivial case where the start is already the goal.
    if start == goal:
        return [start]

    # Initialize the forward BFS frontier from the start node.
    forward_queue: Deque[Node] = deque([start])
    # Initialize the backward BFS frontier from the goal node.
    backward_queue: Deque[Node] = deque([goal])
    # Store parents for the forward search tree.
    forward_parent: Dict[Node, Optional[Node]] = {start: None}
    # Store parents for the backward search tree.
    backward_parent: Dict[Node, Optional[Node]] = {goal: None}
    # Track nodes discovered by the forward search.
    forward_visited: Set[Node] = {start}
    # Track nodes discovered by the backward search.
    backward_visited: Set[Node] = {goal}

    # Define a helper that merges the two partial trees at a meeting point.
    def build_meeting_path(meeting_node: Node) -> List[Node]:
        # Create a list for the start-to-meeting segment.
        forward_path: List[Node] = []
        # Begin from the meeting node and walk back toward the start.
        current: Optional[Node] = meeting_node
        # Continue until the start-side root is reached.
        while current is not None:
            # Append the current node to the forward-side path.
            forward_path.append(current)
            # Move to its forward parent.
            current = forward_parent[current]
        # Reverse the segment so it runs from start to meeting node.
        forward_path.reverse()

        # Create a list for the meeting-to-goal segment.
        backward_path: List[Node] = []
        # Start from the node after the meeting point on the backward side.
        current = backward_parent[meeting_node]
        # Continue walking until the goal-side root is reached.
        while current is not None:
            # Append each node along the backward segment.
            backward_path.append(current)
            # Move to the next backward parent.
            current = backward_parent[current]

        # Concatenate the two halves into one full path.
        return forward_path + backward_path

    # Continue while both frontiers still contain nodes to expand.
    while forward_queue and backward_queue:
        # Expand one full layer from the forward frontier.
        for _ in range(len(forward_queue)):
            # Pop the next forward node.
            current = forward_queue.popleft()
            # Explore each of its neighbors.
            for neighbor in graph.get(current, []):
                # Skip neighbors already seen by the forward search.
                if neighbor not in forward_visited:
                    # Mark the neighbor as reached by the forward search.
                    forward_visited.add(neighbor)
                    # Record its forward parent.
                    forward_parent[neighbor] = current
                    # If the backward search has already seen this node, join the paths.
                    if neighbor in backward_visited:
                        return build_meeting_path(neighbor)
                    # Otherwise add it to the forward frontier.
                    forward_queue.append(neighbor)

        # Expand one full layer from the backward frontier.
        for _ in range(len(backward_queue)):
            # Pop the next backward node.
            current = backward_queue.popleft()
            # Explore each of its neighbors.
            for neighbor in graph.get(current, []):
                # Skip neighbors already seen by the backward search.
                if neighbor not in backward_visited:
                    # Mark the neighbor as reached by the backward search.
                    backward_visited.add(neighbor)
                    # Record its backward parent.
                    backward_parent[neighbor] = current
                    # If the forward search has already seen this node, join the paths.
                    if neighbor in forward_visited:
                        return build_meeting_path(neighbor)
                    # Otherwise add it to the backward frontier.
                    backward_queue.append(neighbor)

    # Return None if the two search waves never meet.
    return None
