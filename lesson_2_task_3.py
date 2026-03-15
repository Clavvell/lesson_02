import math

def square (side):
    return math.ceil(side ** 2)

side = float (input("Введите длину стороны: "))
print(f"Площадь: {square (side)}")