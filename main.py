import math

def y(x):
    return math.sqrt(2*x*x + 1) / (3 + x*x)

x0 = float(input("X0: "))
h = float(input("h: "))

# Проверка, что h не равен 0
if h == 0:
    print("Ошибка: h не может быть равен 0")
    exit()  # Завершение программы

x_prev, y_prev = x0, y(x0)
x_curr, y_curr = x0 + h, y(x0 + h)

print(f"{'X':<8} {'Y(X)':<10}")
print(f"{x_prev:<8.3f} {y_prev:<10.6f}")

while y_curr > y_prev:
    print(f"{x_curr:<8.3f} {y_curr:<10.6f}")
    x_prev, y_prev = x_curr, y_curr
    x_curr += h
    y_curr = y(x_curr)

print(f"{x_curr:<8.3f} {y_curr:<10.6f}")
print(f"\nМаксимум: X={x_prev:.3f}, Y={y_prev:.6f}")