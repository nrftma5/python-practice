# Returns the smallest number in a list without using min()


def smallest(numbers):
    least = numbers[0]
    for x in range(0, len(numbers)):
        if numbers[x] < least:
            least = numbers[x]
    return least

print(smallest([4, 2, -9]))  