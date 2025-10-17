from tiles import TilesNode
from queue import PriorityQueue


def heuristic(node: TilesNode) -> int:
    """
    Evaluate the heuristic value of the current node.
    This implementation simply counts the number of misplaced tiles.

    Returns
    -------
    heuristic_value : int
        The heuristic value of the current node.
    """
    
     misplaced_count = 0
    
    for i in range(1, 16):
        
        current_row, current_col = None, None
        goal_row, goal_col = (i-1) // 4, (i-1) % 4
        
        for row_idx, row in enumerate(node.state):
            for col_idx, tile_value in enumerate(row):
                if tile_value == i:
                    current_row, current_col = row_idx, col_idx
                    break
            if current_row is not None:
                break

        misplaced_count += abs(current_row - goal_row) + abs(current_col - goal_col)
    
    return misplaced_count
    
    raise NotImplementedError("Implement this function as part of the assignment.")


def AStar(root, heuristic: callable) -> TilesNode or None:  # type: ignore
    unexplored = PriorityQueue()
    counter = 0
    unexplored.put((0, counter, root))
    # HINT: PriorityQueue.put() takes a tuple as input
    # To sort the queue items, it uses the first element of each tuple
    # If the first elements are equal, it uses the second element, and so on
    # You may implement a counter to resolve ties
    explored = set()
    g_score = {root: 0}
    f_score = {root: heuristic(root)}
    
    while not unexplored.empty():
        
        current_queue = unexplored.get()
        
        current_node = current_queue[2]
        current_score = current_queue[0]
        parent_g_score = current_queue[3]

        if(current_node.is_goal()):
            return current_node.get_path()
        
        else:
            for child in current_node.get_children():
                unexplored.put(heuristic(child) + parent_g_score + 1, ++counter, current_node, parent_g_score + 1)

    return None  # return None if no path was found
