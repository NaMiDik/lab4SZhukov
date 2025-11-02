def greedy_salary(n):
    nominals = [100, 50, 20, 10, 5, 2, 1]
    result = {}

    for v in nominals:
        if n >= v:
            count = n // v
            result[v] = count
            n -= count * v

    return result


amount = int(input("Введіть суму зарплати (грн): "))
result = greedy_salary(amount)

print("\nОптимальний розподіл купюр:")
for k, v in result.items():
    print(f"{k} грн × {v}")
