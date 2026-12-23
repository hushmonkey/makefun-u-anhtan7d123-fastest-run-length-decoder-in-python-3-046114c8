import os

def run_length_decode(input_path, output_path):
    with open(input_path, 'r') as f:
        line = f.readline().strip()
    
    result = []
    i = 0
    n = len(line)
    while i < n:
        char = line[i]
        i += 1
        # read count
        count_str = ''
        while i < n and line[i].isdigit():
            count_str += line[i]
            i += 1
        count = int(count_str)
        result.append(char * count)
    
    with open(output_path, 'w') as f:
        f.write(''.join(result) + '\n')

if __name__ == '__main__':
    import sys
    input_path = '/input/' + sys.argv[1] + '.in'
    output_path = '/output/' + sys.argv[1] + '.out'
    run_length_decode(input_path, output_path)