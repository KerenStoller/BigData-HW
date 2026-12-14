#!/usr/bin/env python3
"""mapper_ex2.py - case-insensitive word count, strips trailing commas/dots"""

import sys

def read_input(file):
    for line in file:
        yield line.split()

def main(separator='\t'):
    for words in read_input(sys.stdin):
        for word in words:
            word = word.rstrip(',.').lower()   # strip trailing commas/dots, ignore case
            if word:                           # skip tokens that were only punctuation
                print('%s%s%d' % (word, separator, 1))

if __name__ == "__main__":
    main()
