import os
import sys


def popcount(x):
    return bin(x).count('1')


def solve(U, masks):
    """Greedy set cover: repeatedly pick the subset covering most uncovered elements.

    Returns the number of subsets selected (may not be minimum), or -1 if impossible.
    """
    full = (1 << U) - 1

    covered = 0
    for m in masks:
        covered |= m
    if covered != full:
        return -1

    unc = full
    count = 0
    while unc:
        best = max(masks, key=lambda m: popcount(m & unc))
        unc &= ~best
        count += 1
    return count


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')

    names = [n for n in os.listdir(input_dir) if n.endswith('.in')]
    if not names:
        sys.exit(1)
    name = names[0]
    with open(os.path.join(input_dir, name)) as f:
        lines = f.read().split('\n')

    T = int(lines[0])
    idx = 1
    answers = []
    for _ in range(T):
        U, M = map(int, lines[idx].split())
        idx += 1
        masks = []
        for _ in range(M):
            parts = lines[idx].split()
            idx += 1
            k = int(parts[0])
            m = 0
            for j in range(1, k + 1):
                m |= 1 << int(parts[j])
            masks.append(m)
        answers.append(str(solve(U, masks)))

    with open(os.path.join(output_dir, name[:-3] + '.out'), 'w') as f:
        f.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()