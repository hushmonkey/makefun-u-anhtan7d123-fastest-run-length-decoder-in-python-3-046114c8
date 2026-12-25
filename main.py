#!/usr/bin/env python3

import sys
import os

def decode_rle(line):
    """Decode a run-length encoded line."""
    result = []
    i = 0
    n = len(line)
    while i < n:
        char = line[i]
        i += 1
        # Read the count (one or more digits)
        count_str = ''
        while i < n and line[i].isdigit():
            count_str += line[i]
            i += 1
        count = int(count_str)
        result.append(char * count)
    return ''.join(result)

def main():
    # Get the input file path from command line argument
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <input_file>", file=sys.stderr)
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = input_file.replace('input/', 'output/').replace('.in', '.out')
    
    # Read input
    with open(input_file, 'r') as f:
        line = f.readline().strip()
    
    # Decode
    decoded = decode_rle(line)
    
    # Write output
    with open(output_file, 'w') as f:
        f.write(decoded + '\n')

if __name__ == '__main__':
    main()
