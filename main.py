import sys

def main():
    # Read the input file
    with open('/input/0.in', 'r') as f:
        line = f.readline().strip()
    
    # Parse the run-length encoded line
    i = 0
    result = []
    while i < len(line):
        char = line[i]
        i += 1
        # Parse the count (could be multiple digits)
        count_str = ''
        while i < len(line) and line[i].isdigit():
            count_str += line[i]
            i += 1
        count = int(count_str)
        result.append(char * count)
    
    # Write the output file
    with open('/output/0.out', 'w') as f:
        f.write(''.join(result) + '\n')

if __name__ == '__main__':
    main()