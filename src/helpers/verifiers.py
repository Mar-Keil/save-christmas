def verify_two_ints(value: str) -> list[int]:
    numbers = value.replace(",", " ").split()

    if len(numbers) != 2:
        raise ValueError("Expected exactly two integers.")

    return [int(number) for number in numbers]


def verify_eight_ints(value: str) -> list[int]:
    numbers = [int(number) for number in value.replace(",", " ").split()]

    if sorted(numbers) != list(range(1, 9)):
        raise ValueError("Expected each number from 1 to 8 exactly once.")

    return numbers
