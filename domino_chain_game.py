"""Domino chain builder: longest valid chain from a set of tiles."""
import random

def double_six_set():
    return [(a, b) for a in range(7) for b in range(a, 7)]

def longest_chain(tiles):
    """Backtracking search; returns longest chain as oriented tiles."""
    best = []
    def extend(chain, remaining):
        nonlocal best
        if len(chain) > len(best):
            best = chain[:]
        if not remaining:
            return
        end = chain[-1][1] if chain else None
        for i, (a, b) in enumerate(remaining):
            rest = remaining[:i] + remaining[i + 1:]
            if end is None:
                extend([(a, b)], rest)
                if a != b:
                    extend([(b, a)], rest)
            elif a == end:
                extend(chain + [(a, b)], rest)
            elif b == end:
                extend(chain + [(b, a)], rest)
    extend([], list(tiles))
    return best

def is_valid_chain(chain):
    return all(chain[i][1] == chain[i + 1][0]
               for i in range(len(chain) - 1))

def open_ends(chain):
    if not chain:
        return None
    return chain[0][0], chain[-1][1]

def unused_tiles(tiles, chain):
    used = [tuple(sorted(t)) for t in chain]
    return [t for t in tiles if tuple(sorted(t)) not in used
            or used.remove(tuple(sorted(t)))]

def render_chain(chain):
    return " - ".join(f"[{a}|{b}]" for a, b in chain)

def pips(tiles):
    return sum(a + b for a, b in tiles)

def score_hand(hand):
    """Penalty points left in hand if the round ended now."""
    return pips(hand)

def best_opening(hand):
    """Tile whose removal leaves the longest possible chain."""
    results = []
    for tile in hand:
        rest = [t for t in hand if t != tile]
        results.append((len(longest_chain(rest)), tile))
    return max(results)

def doubles(hand):
    return [t for t in hand if t[0] == t[1]]

def extra_demo():
    rng = random.Random(21)
    hand = rng.sample(double_six_set(), 7)
    print("\nExtra hand:", hand)
    print("Doubles:", doubles(hand), "| penalty pips:", score_hand(hand))
    length, tile = best_opening(hand)
    print(f"Best opening tile {tile} leaves a chain of {length}")

def demo():
    rng = random.Random(5)
    hand = rng.sample(double_six_set(), 10)
    print("Hand:", hand, "| total pips:", pips(hand))
    chain = longest_chain(hand)
    print("\nLongest chain:", len(chain), "of", len(hand), "tiles")
    print(render_chain(chain))
    print("Valid:", is_valid_chain(chain), "| open ends:", open_ends(chain))
    left = unused_tiles(hand, chain)
    print("Unused:", left, "| leftover pips:", pips(left))
    # A hand that chains fully.
    neat = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)]
    full = longest_chain(neat)
    print("\nNeat hand chain:", render_chain(full),
          "| uses all:", len(full) == len(neat))
    extra_demo()

if __name__ == "__main__":
    demo()
