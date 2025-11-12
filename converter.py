def int_to_roman(n):
    # Input validation
    if not isinstance(n, int):
        raise ValueError("Input must be an integer.")
    if n <= 0 or n > 3999:
        raise ValueError("Input must be between 1 and 3999 inclusive.")

    roman_pieces = [
        (1000, 'M'),
        (900, 'CM'),
        (500, 'D'),
        (400, 'CD'),
        (100, 'C'),
        (90, 'XC'),
        (50, 'L'),
        (40, 'XL'),
        (10, 'X'),
        (9, 'IX'),
        (5, 'V'),
        (4, 'IV'),
        (1, 'I'),
    ]

    result_parts = []
    remaining = n
    for value, numeral in roman_pieces:
        count = remaining // value
        if count:
            result_parts.append(numeral * count)
            remaining -= value * count
        if remaining == 0:
            break

    return ''.join(result_parts)
