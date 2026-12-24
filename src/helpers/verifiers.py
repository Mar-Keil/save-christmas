def verify_two_ints(value: str) -> list[int]:
    numbers = value.replace(",", " ").split()

    if len(numbers) != 2:
        raise ValueError("Expected exactly two integers.")

    return [int(number) for number in numbers]
