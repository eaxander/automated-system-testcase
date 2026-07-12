# Пример 6: Пятая степень сложности O(n^5)
def count_quintuple_combinations(arr):
    """
    Для массива длины n выполняются пять вложенных цикла,
    каждый по диапазону [0, n), всего выполняется n^5 шагов.
    """
    n = len(arr)
    count = 0
    for i1 in range(n):
        for i2 in range(n):
            for i3 in range(n):
                for i4 in range(n):
                    for i5 in range(n):
                        # Здесь могла бы быть любая константная работа,
                        # но даже просто инкремент — это n^5 операций
                        count += 1
    return count

# Пример вызова
if __name__ == "__main__":
    arr = list(range(10))       # n = 10
    print(count_quintuple_combinations(arr))  # 10^5 = 100000
