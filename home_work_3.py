# Кнута-Морріса-Пратта
def kmp_search(text, pattern):
    n, m = len(text), len(pattern)
    if m == 0:
        return 0
    lps = [0] * m
    length = 0
    i = 1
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

# Рабіна-Карпа
def rabin_karp_search(text, pattern):
    n, m = len(text), len(pattern)
    if m == 0: return 0
    base = 256
    mod = 10**9 + 7
    hpattern = 0
    htext = 0
    h = 1
    for i in range(m-1):
        h = (h * base) % mod
    for i in range(m):
        hpattern = (base * hpattern + ord(pattern[i])) % mod
        htext = (base * htext + ord(text[i])) % mod
    for i in range(n - m + 1):
        if hpattern == htext:
            if text[i:i+m] == pattern:
                return i
        if i < n - m:
            htext = (htext - ord(text[i]) * h) % mod
            htext = (htext * base + ord(text[i + m])) % mod
            htext = (htext + mod) % mod
    return -1

# Боєра-Мура
def boyer_moore_search(text, pattern):
    n, m = len(text), len(pattern)
    if m == 0:
        return 0
    bad_char = {c: -1 for c in set(text)}
    for i, c in enumerate(pattern):
        bad_char[c] = i
    s = 0
    while s <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1
        if j < 0:
            return s
        else:
            s += max(1, j - bad_char.get(text[s + j], -1))
    return -1

# Висновки

- **Boyer-Moore** показав найшвидшу роботу для обох текстів і для реальних, і для вигаданих підрядків.  
- **Knuth-Morris-Pratt** працює стабільно, але повільніше.  
- **Рабін-Карп** має найнижчу ефективність через додаткові обчислення хешів.  
- **Висновок: для пошуку підрядків у великих текстах найбільш ефективним є алгоритм Boyer-Moore.
