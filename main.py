def greet(name: str) -> str:
    return f"Hello, {name}!"


def main() -> None:
    print(greet("world"))

    # Try some basics
    numbers = [1, 2, 3, 4, 5]
    squares = [n ** 2 for n in numbers]
    print("Squares:", squares)


if __name__ == "__main__":
    main()
