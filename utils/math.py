from typing import List


def sum_list(input_list: List[int]) -> int:
    output_sum = 0

    for num in input_list:
        output_sum += num

    return output_sum
