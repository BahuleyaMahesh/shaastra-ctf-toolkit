
import socket
import json
import re
import time
from pathlib import Path

HOST = "34.100.195.217"
PORT = 5002
TIMEOUT = 10
MAX_RECONNECTS = 5

DIRS = {
    "w": (0, -1),
    "s": (0, 1),
    "a": (-1, 0),
    "d": (1, 0)
}

OPPOSITE = {
    "w": "s",
    "s": "w",
    "a": "d",
    "d": "a"
}

# Previous run established that this move terminated
# the connection. Skip it on a fresh deterministic maze.
KNOWN_DANGEROUS = {
    ((0, 3), "w")
}

visited = {(0, 0)}
walls = set()
dangerous = set(KNOWN_DANGEROUS)
edges = set()
tested = {}
clues = []
events = []

sock = None
buffer = b""
moves = 0
found_flag = None
running = True


def add_event(message):
    print(message)
    events.append(message)


def get_position(path):
    x, y = 0, 0

    for direction in path:
        dx, dy = DIRS[direction]
        x += dx
        y += dy

    return (x, y)


def get_key(pos):
    return f"{pos[0]},{pos[1]}"


def save_state():
    data = {
        "host": HOST,
        "port": PORT,
        "visited": sorted([list(p) for p in visited]),
        "edges": [
            [list(a), list(b)] for a, b in edges
        ],
        "walls": [
            [list(p), d] for p, d in walls
        ],
        "dangerous": [
            [list(p), d] for p, d in dangerous
        ],
        "tested": {
            get_key(p): sorted(dirs)
            for p, dirs in tested.items()
        },
        "clues": clues,
        "events": events,
        "moves": moves,
        "flag": found_flag
    }

    Path("maze_map.json").write_text(
        json.dumps(data, indent=2),
        encoding="utf-8"
    )


def check_flag(response):
    global found_flag, running

    match = re.search(
        r"Shaastra\{[^}\r\n]+\}",
        response,
        re.IGNORECASE
    )

    if match:
        found_flag = match.group(0)
        running = False

        print("\n" + "=" * 50)
        print("FLAG FOUND:", found_flag)
        print("=" * 50)

        Path("FLAG.txt").write_text(
            found_flag,
            encoding="utf-8"
        )

        save_state()
        return True

    return False


def remember_response(response):
    if not response:
        return

    interesting = [
        "clue", "hint", "secret", "key",
        "treasure", "flag", "found",
        "exit", "congratulations"
    ]

    if any(word in response.lower() for word in interesting):
        clues.append(response.strip())
        add_event("[CLUE] " + response.strip())

    check_flag(response)


def read_prompt():
    global buffer

    while b"Move>" not in buffer:
        data = sock.recv(4096)

        if not data:
            result = buffer.decode(errors="replace")
            buffer = b""
            return result, True

        buffer += data

    index = buffer.index(b"Move>") + len(b"Move>")
    result = buffer[:index].decode(errors="replace")
    buffer = buffer[index:]

    return result, False


def connect():
    global sock, buffer

    if sock:
        try:
            sock.close()
        except Exception:
            pass

    buffer = b""

    sock = socket.create_connection(
        (HOST, PORT),
        timeout=TIMEOUT
    )

    sock.settimeout(TIMEOUT)

    banner, closed = read_prompt()

    if closed or "Move>" not in banner:
        raise ConnectionError(
            "Could not obtain the initial prompt: " + banner
        )

    print("\n[CONNECTED]")
    print(banner)

    remember_response(banner)

    return banner


def move(direction):
    global moves

    sock.sendall(direction.encode() + b"\n")
    moves += 1

    response, closed = read_prompt()

    print(
        f"[MOVE {moves}] {direction.upper()} "
        f"=> {response.strip()}"
    )

    remember_response(response)

    if found_flag:
        return "flag", response

    if closed:
        return "closed", response

    if "Blocked by a wall" in response:
        return "wall", response

    if "Moved." in response:
        return "moved", response

    return "unknown", response


def add_edge(a, b):
    edges.add((a, b))
    edges.add((b, a))


def reconnect_and_replay(path):
    print("\n[RECOVERY] Reconnecting...")
    
    for attempt in range(1, MAX_RECONNECTS + 1):
        try:
            connect()

            print(
                f"[RECOVERY] Replaying "
                f"{len(path)} known-safe moves"
            )

            for direction in path:
                status, response = move(direction)

                if status == "flag":
                    return True

                if status != "moved":
                    raise RuntimeError(
                        "Known route could not be replayed. "
                        "Maze may be randomized.\n"
                        + response
                    )

            print("[RECOVERY] Position restored.")
            return True

        except Exception as error:
            print(
                f"[RECOVERY] Attempt {attempt} failed: "
                f"{error}"
            )

            time.sleep(2)

    raise ConnectionError(
        "Could not restore the previous position."
    )


def mark_tested(pos, direction):
    tested.setdefault(pos, set()).add(direction)


def render_map():
    if not visited:
        return

    min_x = min(p[0] for p in visited)
    max_x = max(p[0] for p in visited)
    min_y = min(p[1] for p in visited)
    max_y = max(p[1] for p in visited)

    width = (max_x - min_x + 1) * 2 + 1
    height = (max_y - min_y + 1) * 2 + 1

    grid = [
        [" " for _ in range(width)]
        for _ in range(height)
    ]

    def cell(pos):
        x, y = pos
        return (
            2 * (x - min_x) + 1,
            2 * (y - min_y) + 1
        )

    for pos in visited:
        x, y = cell(pos)
        grid[y][x] = "S" if pos == (0, 0) else "."

    for a, b in edges:
        x1, y1 = cell(a)
        x2, y2 = cell(b)

        mx = (x1 + x2) // 2
        my = (y1 + y2) // 2

        grid[my][mx] = "|" if x1 == x2 else "-"

    for pos, direction in walls | dangerous:
        x, y = cell(pos)
        dx, dy = DIRS[direction]

        symbol = "X" if (pos, direction) in dangerous else "#"
        grid[y + dy][x + dx] = symbol

    print("\n" + "=" * 45)
    print("DISCOVERED LABYRINTH")
    print("=" * 45)

    for row in grid:
        print("".join(row))

    print("\nS = Start")
    print(". = Visited cell")
    print("- | = Known corridors")
    print("# = Confirmed wall")
    print("X = Dangerous direction")


def explore():
    global running

    path = []

    while running:

        pos = get_position(path)
        visited.add(pos)

        # Find an unexplored direction.
        available = [
            d for d in DIRS
            if d not in tested.get(pos, set())
            and (pos, d) not in dangerous
        ]

        if available:
            direction = available[0]
            mark_tested(pos, direction)

            status, response = move(direction)

            if status == "flag":
                break

            if status == "closed":
                add_event(
                    f"[DANGEROUS] {pos} -> {direction}"
                )

                dangerous.add((pos, direction))
                save_state()

                reconnect_and_replay(path)
                continue

            if status == "wall":
                walls.add((pos, direction))
                save_state()
                continue

            if status == "unknown":
                add_event(
                    "[STOP] Unexpected server response: "
                    + response
                )
                break

            dx, dy = DIRS[direction]
            next_pos = (pos[0] + dx, pos[1] + dy)

            add_edge(pos, next_pos)
            mark_tested(next_pos, OPPOSITE[direction])

            if next_pos not in visited:
                path.append(direction)
                visited.add(next_pos)

            else:
                # Already explored: return to current cell.
                reverse = OPPOSITE[direction]
                status, response = move(reverse)

                if status != "moved":
                    raise RuntimeError(
                        "Failed to return from visited cell: "
                        + response
                    )

            save_state()
            continue

        # All directions tested: backtrack.
        if not path:
            print("\n[COMPLETE] All reachable safe paths explored.")
            break

        reverse = OPPOSITE[path[-1]]

        status, response = move(reverse)

        if status == "flag":
            break

        if status != "moved":
            raise RuntimeError(
                "Backtracking failed: " + response
            )

        path.pop()
        save_state()

    render_map()
    save_state()


def main():
    print("=" * 50)
    print("SHAASTRA LABYRINTH EXPLORER")
    print("=" * 50)

    print("Host:", HOST)
    print("Port:", PORT)

    print("Known dangerous edges:", KNOWN_DANGEROUS)

    try:
        connect()
        explore()

    except KeyboardInterrupt:
        print("\n[STOPPED] User interrupted exploration.")

    except Exception as error:
        print("\n[ERROR]", error)

    finally:
        render_map()
        save_state()

        print("\n========== FINAL REPORT ==========")
        print("Visited cells:", len(visited))
        print("Known corridors:", len(edges) // 2)
        print("Walls:", len(walls))
        print("Dangerous directions:", len(dangerous))
        print("Moves:", moves)
        print("Clues recorded:", len(clues))
        print("Flag:", found_flag or "Not found")

        print("\nFiles saved:")
        print("  maze_map.json")
        if found_flag:
            print("  FLAG.txt")

        if sock:
            sock.close()


if __name__ == "__main__":
    main()
