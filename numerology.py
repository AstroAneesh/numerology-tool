CHALDEAN_LETTER_VALUES = {
    "a": 1,
    "i": 1,
    "j": 1,
    "q": 1,
    "y": 1,
    "b": 2,
    "k": 2,
    "r": 2,
    "c": 3,
    "g": 3,
    "l": 3,
    "s": 3,
    "d": 4,
    "m": 4,
    "t": 4,
    "e": 5,
    "h": 5,
    "n": 5,
    "x": 5,
    "u": 6,
    "v": 6,
    "w": 6,
    "o": 7,
    "z": 7,
    "f": 8,
    "p": 8,
}


def reduce_number(value: int) -> int:
    while value > 9 and value not in {11, 22, 33}:
        value = sum(int(digit) for digit in str(value))
    return value


def calculate_life_path_number(date_of_birth) -> int:
    digits = f"{date_of_birth.year}{date_of_birth.month:02d}{date_of_birth.day:02d}"
    total = sum(int(digit) for digit in digits)
    return reduce_number(total)


def calculate_basic_number(date_of_birth) -> int:
    return reduce_number(date_of_birth.day)


def calculate_chaldean_name_number(full_name: str) -> int:
    total = 0

    for char in full_name.lower():
        if char.isalpha():
            total += CHALDEAN_LETTER_VALUES.get(char, 0)

    if total == 0:
        raise ValueError("Please enter a valid full name.")

    return reduce_number(total)
