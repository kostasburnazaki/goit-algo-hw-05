import timeit


# Алгоритм Боєра-Мура
def boyer_moore(text, pattern):
    m, n = len(pattern), len(text)
    bad = {}

    for i in range(m):
        bad[pattern[i]] = i

    s = 0
    while s <= n - m:
        j = m - 1

        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1

        if j < 0:
            return s
        else:
            s += max(1, j - bad.get(text[s + j], -1))

    return -1


# Алгоритм Кнута-Морріса-Пратта
def kmp_search(text, pattern):
    m, n = len(pattern), len(text)
    lps = [0] * m

    length = 0
    i = 1

    # побудова LPS масиву
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    i = j = 0

    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1

        if j == m:
            return i - j

        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return -1


# Алгоритм Рабіна-Карпа
def rabin_karp(text, pattern, d=256, q=101):
    m, n = len(pattern), len(text)

    if m > n:
        return -1

    h = pow(d, m - 1) % q
    p = 0
    t = 0

    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for s in range(n - m + 1):
        if p == t:
            if text[s:s + m] == pattern:
                return s

        if s < n - m:
            t = (d * (t - ord(text[s]) * h) + ord(text[s + m])) % q
            if t < 0:
                t += q

    return -1


# Зчитування файлу
def read_file(path):
    for enc in ['utf-8', 'cp1251', 'latin1']:
        try:
            with open(path, encoding=enc) as f:
                return f.read()
        except:
            continue
    raise Exception("Помилка читання файлу")


# Бенчмарк
def benchmark(func, text, pattern):
    return timeit.timeit(lambda: func(text, pattern), number=5)


def main():
    text1 = read_file("стаття 1.txt")
    text2 = read_file("стаття 2.txt")

    # підрядки
    real_pattern = "алгоритм"
    fake_pattern = "qwerty_not_exist_123"

    texts = {
        "Стаття 1": text1,
        "Стаття 2": text2
    }

    algorithms = {
        "Boyer-Moore": boyer_moore,
        "KMP": kmp_search,
        "Rabin-Karp": rabin_karp
    }

    results = {}

    for name, text in texts.items():
        print(f"\n===== {name} =====")

        results[name] = {}

        for algo_name, algo_func in algorithms.items():
            time_real = benchmark(algo_func, text, real_pattern)
            time_fake = benchmark(algo_func, text, fake_pattern)

            results[name][algo_name] = (time_real, time_fake)

            print(f"{algo_name}:")
            print(f"  існуючий підрядок: {time_real:.6f} с")
            print(f"  вигаданий підрядок: {time_fake:.6f} с")

        # визначення найшвидшого
        fastest = min(results[name], key=lambda x: sum(results[name][x]))
        print(f"\n>>> Найшвидший для {name}: {fastest}")

    # загальний переможець
    total = {}
    for algo in algorithms.keys():
        total[algo] = sum(
            results[text][algo][0] + results[text][algo][1]
            for text in results
        )

    overall_fastest = min(total, key=total.get)

    print("\n===== Загальний результат =====")
    for algo, t in total.items():
        print(f"{algo}: {t:.6f} с")

    print(f"\n>>> Найшвидший алгоритм загалом: {overall_fastest}")


if __name__ == "__main__":
    main()