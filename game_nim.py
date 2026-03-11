#!/usr/bin/env python3
"""Nim game with optimal strategy — zero deps."""

def nim_value(heaps):
    v = 0
    for h in heaps: v ^= h
    return v

def optimal_move(heaps):
    nv = nim_value(heaps)
    if nv == 0: return None  # losing position
    for i, h in enumerate(heaps):
        target = h ^ nv
        if target < h:
            return (i, h - target)  # take (h-target) from heap i
    return None

def play(heaps):
    print(f"Heaps: {heaps}")
    while any(h > 0 for h in heaps):
        move = optimal_move(heaps)
        if move:
            i, take = move
            heaps[i] -= take
            print(f"  Take {take} from heap {i} → {heaps}")
        else:
            # Losing, take 1 from first non-empty
            for i, h in enumerate(heaps):
                if h > 0: heaps[i] -= 1; print(f"  Take 1 from heap {i} → {heaps}"); break

def test():
    assert nim_value([3, 4, 5]) == 2
    assert nim_value([1, 1]) == 0  # losing for mover
    m = optimal_move([3, 4, 5])
    assert m is not None
    i, take = m
    heaps = [3, 4, 5]; heaps[i] -= take
    assert nim_value(heaps) == 0  # leaves opponent in losing position
    assert optimal_move([1, 1]) is None  # no winning move
    print(f"Optimal from [3,4,5]: take {take} from heap {i}")
    print("All tests passed!")

if __name__ == "__main__": test()
