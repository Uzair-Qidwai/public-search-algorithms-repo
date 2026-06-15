"""Unit tests for the uninformed search repository."""

# Import Python's built-in unittest framework.
import unittest

# Import the search implementations under test.
from search_algorithms import (
    bidirectional_search,
    breadth_first_search,
    depth_first_search,
    depth_limited_search,
    iterative_deepening_search,
    reconstruct_path,
    uniform_cost_search,
)


# Define a unittest test case that covers the uninformed search algorithms.
class TestUninformedSearchAlgorithms(unittest.TestCase):
    # Prepare shared graph fixtures before each test method runs.
    def setUp(self) -> None:
        # Define an unweighted graph for BFS, DFS, DLS, IDS, and bidirectional search.
        self.graph = {
            'A': ['B', 'C'],
            'B': ['D', 'E'],
            'C': ['F'],
            'D': [],
            'E': ['G'],
            'F': [],
            'G': [],
            'Z': [],
        }
        # Define a weighted graph for uniform-cost search.
        self.weighted_graph = {
            'A': [('B', 1), ('C', 4)],
            'B': [('D', 2), ('E', 5)],
            'C': [('F', 1)],
            'D': [],
            'E': [('G', 1)],
            'F': [],
            'G': [],
            'Z': [],
        }
        # Store the shallowest path for the unweighted graph.
        self.unweighted_solution = ['A', 'B', 'E', 'G']
        # Store the optimal weighted path for uniform-cost search.
        self.weighted_solution = ['A', 'B', 'E', 'G']
        # Store the optimal path cost for uniform-cost search.
        self.weighted_cost = 7

    # Verify that the shared path reconstruction helper works correctly.
    def test_reconstruct_path(self) -> None:
        # Create a small parent map.
        parent = {'A': None, 'B': 'A', 'E': 'B', 'G': 'E'}
        # Assert that the helper reconstructs the expected path.
        self.assertEqual(reconstruct_path(parent, 'G'), ['A', 'B', 'E', 'G'])

    # Verify that BFS returns the expected shallowest path.
    def test_breadth_first_search_returns_expected_path(self) -> None:
        # Run BFS from A to G.
        path = breadth_first_search(self.graph, 'A', 'G')
        # Assert that BFS finds the known shallowest path.
        self.assertEqual(path, self.unweighted_solution)

    # Verify that DFS returns a valid path from start to goal.
    def test_depth_first_search_returns_valid_path(self) -> None:
        # Run DFS from A to G.
        path = depth_first_search(self.graph, 'A', 'G')
        # Assert that DFS found some path.
        self.assertIsNotNone(path)
        # Assert that the path starts at the correct node.
        self.assertEqual(path[0], 'A')
        # Assert that the path ends at the goal node.
        self.assertEqual(path[-1], 'G')

    # Verify that DLS finds the goal when the limit is large enough.
    def test_depth_limited_search_finds_goal_when_limit_is_sufficient(self) -> None:
        # Run DLS with a depth limit that can reach the goal.
        path = depth_limited_search(self.graph, 'A', 'G', limit=3)
        # Assert that the goal is found.
        self.assertEqual(path, self.unweighted_solution)

    # Verify that DLS fails when the depth limit is too small.
    def test_depth_limited_search_returns_none_when_limit_is_too_small(self) -> None:
        # Run DLS with a depth limit that is too small.
        path = depth_limited_search(self.graph, 'A', 'G', limit=1)
        # Assert that no path is found.
        self.assertIsNone(path)

    # Verify that IDS eventually finds the shallowest solution.
    def test_iterative_deepening_search_returns_expected_path(self) -> None:
        # Run IDS with a maximum depth larger than the solution depth.
        path = iterative_deepening_search(self.graph, 'A', 'G', max_depth=5)
        # Assert that IDS finds the expected shallowest path.
        self.assertEqual(path, self.unweighted_solution)

    # Verify that UCS returns the expected optimal path and cost.
    def test_uniform_cost_search_returns_optimal_result(self) -> None:
        # Run UCS from A to G on the weighted graph.
        result = uniform_cost_search(self.weighted_graph, 'A', 'G')
        # Assert that a solution was found.
        self.assertIsNotNone(result)
        # Unpack the returned cost and path.
        cost, path = result
        # Assert that the reported cost is optimal.
        self.assertEqual(cost, self.weighted_cost)
        # Assert that the returned path is the expected optimal path.
        self.assertEqual(path, self.weighted_solution)

    # Verify that bidirectional search returns the expected path.
    def test_bidirectional_search_returns_expected_path(self) -> None:
        # Run bidirectional search from A to G.
        path = bidirectional_search(self.graph, 'A', 'G')
        # Assert that the expected path is returned.
        self.assertEqual(path, self.unweighted_solution)

    # Verify that BFS reports failure for an unreachable goal.
    def test_breadth_first_search_returns_none_for_unreachable_goal(self) -> None:
        # Run BFS from A to an isolated node.
        path = breadth_first_search(self.graph, 'A', 'Z')
        # Assert that BFS reports failure.
        self.assertIsNone(path)

    # Verify that IDS reports failure when the goal is unreachable.
    def test_iterative_deepening_search_returns_none_for_unreachable_goal(self) -> None:
        # Run IDS from A to an isolated node.
        path = iterative_deepening_search(self.graph, 'A', 'Z', max_depth=5)
        # Assert that IDS reports failure.
        self.assertIsNone(path)

    # Verify that UCS reports failure for an unreachable goal.
    def test_uniform_cost_search_returns_none_for_unreachable_goal(self) -> None:
        # Run UCS from A to an isolated node.
        result = uniform_cost_search(self.weighted_graph, 'A', 'Z')
        # Assert that UCS reports failure.
        self.assertIsNone(result)


# Run the tests when this file is executed directly.
if __name__ == '__main__':
    # Start the unittest command-line runner.
    unittest.main()
