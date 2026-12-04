def prefix_function(s):
    pi = [0] * len(s)

    for i in range(1, len(s)):
        j = pi[i - 1]

        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]

        if s[i] == s[j]:
            j += 1

        pi[i] = j

    return pi


def find_substrings(S, T):
    if not T:
        return []

    result = []
    combined = T + "#" + S

    pi = prefix_function(combined)

    for i in range(len(T) + 1, len(combined)):
        if pi[i] == len(T):
            result.append(i - 2 * len(T))

    return result


if __name__ == "__main__":
    S = input()
    T = input()

    answer = find_substrings(S, T)

    print(*answer)
