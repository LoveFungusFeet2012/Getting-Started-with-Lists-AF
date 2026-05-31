def square_filter(first, last):
    odd_squares = []
    even_squares = []

    for num in range(first, last + 1):
        square = num ** 2

        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)

    print("Even square values:", even_squares)
    print("Odd square values:", odd_squares)


# Example
square_filter(1, 10)