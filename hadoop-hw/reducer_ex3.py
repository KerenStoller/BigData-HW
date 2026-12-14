#!/usr/bin/env python3
"""reducer_ex3.py - word count, but emits only the 3 highest counts.
Run with -numReduceTasks 1 so a single reducer sees every word."""

import heapq
from itertools import groupby
from operator import itemgetter
import sys

TOP_N = 3

def read_mapper_output(file, separator='\t'):
    for line in file:
        yield line.rstrip().split(separator, 1)

def main(separator='\t'):
    data = read_mapper_output(sys.stdin, separator=separator)
    totals = []
    for current_word, group in groupby(data, itemgetter(0)):
        try:
            total_count = sum(int(count) for current_word, count in group)
        except ValueError:
            continue
        totals.append((total_count, current_word))
    # keep only the top N, sorted by count descending, all inside the reducer
    for count, word in heapq.nlargest(TOP_N, totals):
        print("%s%s%d" % (word, separator, count))

if __name__ == "__main__":
    main()
