import math


def generate_extended_seed(seed, length):
    extended_seed = seed
    n = 1

    while len(extended_seed) < length:
        bit = extended_seed[n - 1 : (n * 2) - 1]
        extended_seed += bit[::-1]
        n += 1

    return extended_seed


def get_summation(n):
    return n * (n + 1) // 2


def get_char_at_position(seed, position):
    if position < len(seed):
        return seed[position]
    algo_step = which_algo_step(seed, position)
    prev_summation = get_summation(algo_step - 1)
    x = position - len(seed) - prev_summation
    reference_position = ((2 * algo_step) - x - 2)  # + len(seed)
    return get_char_at_position(seed, reference_position)


def which_algo_step(seed, position):
    algo_position = position - len(seed)
    f = int(math.sqrt(algo_position * 2))
    f_summation = get_summation(f)
    if f_summation + len(seed) > position:
        return f
    else:
        return f + 1


def part_1(lines):
    seed = lines[0].split(": ")[1]
    p_start = int(lines[1].split(": ")[1])
    p_length = int(lines[2].split(": ")[1])

    extended_seed = generate_extended_seed(seed, p_start + p_length)
    print("part 1:", extended_seed[p_start - 1 :p_start + p_length - 1])


def part_2(lines):
    seed = lines[0].split(": ")[1]
    p_start = int(lines[1].split(": ")[1])
    p_length = int(lines[2].split(": ")[1])

    p_start += 100000000000000

    password = ''

    for i in range(p_start - 1, p_start + p_length - 1):
        password += get_char_at_position(seed, i)

    print("part 2:", password)

    # for each given character (so starting at seed[59] for the sample input part 1)
    # seed[n] = ...
    # figure out which step (S) of the algorithm this happened in:
    #   (n - len(og_seed)) * 2, sqrt of that, floor the sqrt = f
    #   if ((f * f+1) / 2) + len(og_seed) > n, then it happened in algo step f
    #   otherwise, it happened in algo step f+1
    # then calculate summation(1 + 2 + ... + (S - 1))
    # then calculate how much to add to the previous summation to get the current n in seed[n]
    # ie seed[len(og_seed) + prev_summation + x] = seed[S + (S - (x + 1)) - 1]
    # or seed[len(og_seed) + prev_summation + x] = seed[2*S - x - 2]
    # ^^^


def main():
    with open("./inputs/day08.txt") as file:
        lines = list(map(str.strip, file.readlines()))
    part_1(lines)
    part_2(lines)


if __name__ == "__main__":
    main()




"""
day 08 scratch

55
(n * (n + 1)) / 2 = 55
times 2
n * (n + 1) = 110
n^2 + n = 110
find two numbers that multiply to the target value (110) and differ by 1

10,000,000

my minimum seed length is 100000000001360 (100000000000000 + 1344 + 16)
doubled, that's 200000000002720
sqrt of the doubled is 14142135.623827117
1 + 2 + 3 + ... + 14142136 = 100000012392316
So it takes 14,142,136 steps of the algorithm to produce a long-enough seed

where l = seed length
seed[0] = seed[0]
seed[1] = seed[1]
seed[2] = seed[2]
...

algo step 1
seed[l] = seed[0]

algo step 2
seed[l + 1] = seed[2]
seed[l + 2] = seed[1]

algo step 3
seed[l + 3] = seed[4]
seed[l + 4] = seed[3]
seed[l + 5] = seed[2]

algo step 4
seed[l + 6] = seed[6]    seed[4 + 3 - 1]
seed[l + 7] = seed[5]    seed[4 + 2 - 1]
seed[l + 8] = seed[4]    seed[4 + 1 - 1]
seed[l + 9] = seed[3]    seed[4 + 0 - 1]

algo step 5
seed[l + 10] = seed[8]
seed[l + 11] = seed[7]
seed[l + 12] = seed[6] 
seed[l + 13] = seed[5]
seed[l + 14] = seed[4]

...

algo step n
seed[l + summation(n - 1) + 0]   = seed[n + (n-1) - 1] 
seed[l + summation(n - 1) + 1]   = seed[n + (n-2) - 1]
seed[l + summation(n - 1) + 2]   = seed[n + (n-3) - 1] 
seed[l + summation(n - 1) + ...] = seed[n + ... - 1]
seed[l + summation(n - 1) + n-1] = seed[n + (n-n) - 1]


seed[x] = ...
first take

"""