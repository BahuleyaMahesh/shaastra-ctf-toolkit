#!/usr/bin/env python3
"""
Protocol-independent DFS skeleton.

Implement try_move(position, direction) for the exact challenge protocol.
It must return (status, new_position), where status is one of:
  "moved", "blocked", "fatal", "goal".
"""
from collections import defaultdict

DIRECTIONS = {"w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}

def add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def explore(start, try_move):
    visited = {start}
    graph = defaultdict(set)
    walls = set()
    path = []

    def dfs(position):
        for command, delta in DIRECTIONS.items():
            target = add(position, delta)
            if (position, command) in walls or target in visited:
                continue
            status, actual_position = try_move(position, command)
            if status == "fatal":
                raise RuntimeError(f"Fatal route from {position} via {command}")
            if status == "blocked":
                walls.add((position, command))
                continue
            if status == "goal":
                return actual_position
            if status != "moved" or actual_position != target:
                raise ValueError(f"Unexpected move result: {status}, {actual_position}")
            graph[position].add(target)
            graph[target].add(position)
            visited.add(target)
            path.append((position, command, target))
            result = dfs(target)
            if result is not None:
                return result
            reverse = {"w": "s", "s": "w", "a": "d", "d": "a"}[command]
            back_status, back_position = try_move(target, reverse)
            if back_status != "moved" or back_position != position:
                raise RuntimeError("Backtracking failed; stopping safely")
        return None

    goal = dfs(start)
    return {"visited": visited, "graph": dict(graph), "walls": walls, "path": path, "goal": goal}

if __name__ == "__main__":
    raise SystemExit("Import explore() and provide a challenge-specific try_move() adapter.")
