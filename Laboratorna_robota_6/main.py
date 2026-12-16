from decorator import notify_about_start


@notify_about_start
def sum_up_numbers(a: int, b: int) -> int:
    total = a + b
    return total


if __name__ == '__main__':
    print(sum_up_numbers(1, 2))
