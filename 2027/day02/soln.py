#!/usr/bin/env python3
import bisect
import fileinput
import heapq
import sys
import math
from collections import Counter, defaultdict, deque
from datetime import datetime, timedelta
from functools import lru_cache, wraps
from itertools import combinations, permutations
from math import floor, sqrt
from time import time_ns

def a(lines):
    result = 0
    state = deque('roygbv')
    line = deque(lines[0])
    # print(state)
    # print(line)
    lc = 'r'
    lp = 0
    for c in line:
        while state[0] != c:
            state.rotate(-1)
            result += 1
        # print(f'Took {result - lp} steps to get from {lc} to {state[0]}')
        lp = result
        lc = state[0]
        state.rotate(-1)
        result += 1
    print(result-1)
    return result


def b(lines):
    result = 0
    state = deque('roygbv')
    state.rotate(-1)
    line = Counter(lines[0])
    while (sum(v for v in line.values())):
        # print(f'Current position: {state[0]}')
        # print(f'Valid next steps: {line}')
        for i, c in enumerate(reversed(state)):
            i = len(state) - i
            if line[c] > 0:
                # print(f'Valid next step: {c} i={i}')
                line[c] -= 1
                result += i
                state.rotate(-i)
                break
    print(result)


lines = []
for line in fileinput.input():
    lines.append(line.strip())


class Timer(object):
    def __init__(self, description):
        self.description = description
    def __enter__(self):
        self.start = time_ns()
    def __exit__(self, type, value, traceback):
        self.end = time_ns()
        d = self.end - self.start
        if d > 1_000_000_000:
            d /= 1_000_000_000
            u = "s"
        elif d > 1_000_000:
            d /= 1_000_000
            u = "ms"
        elif d > 1_000:
            d /= 1_000
            u = "µs"
        else:
            u = "ns"
        print("{}: {} {}".format(self.description, d, u))


def main():
    with Timer("Part 1"):
        a(lines)

    with Timer("Part 2"):
        b(lines)


if __name__ == "__main__":
    main()
