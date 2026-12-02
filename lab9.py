import math
def calc_sum(x):
    total_sum = 0
    for k in range(1, 13):
        numerator = math.sin(k * x) + k
        denominator = (x + 0.1) ** (1 / k) + 6 * k
        total_sum += numerator / denominator
    return total_sum
x = float(input("Введіть значення x (x > -0.1): "))
if x <= -0.1:
    print("Помилка! Значення x повинно бути більшим за -0.1.")
else:
    s = calc_sum(x)
    print(f"Значення суми S = {s:.4f}")