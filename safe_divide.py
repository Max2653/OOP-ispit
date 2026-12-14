def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Помилка"


print("10 / 2 =", safe_divide(10, 2))
print("10 / 0 =", safe_divide(10, 0))
