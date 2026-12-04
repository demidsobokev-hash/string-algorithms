def cyclic_shift(S, T):
    if len(S) != len(T):
        return -1

    doubled = S + S

    index = doubled.find(T)

    if index == -1 or index == len(S):
        return -1

    return index


if __name__ == "__main__":
    S = input()
    T = input()

    print(cyclic_shift(S, T))
