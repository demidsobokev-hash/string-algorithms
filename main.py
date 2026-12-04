from substring_search import find_substrings
from cyclic_shift import cyclic_shift


print("Поиск подстроки:")

S = input()
T = input()

print(*find_substrings(S, T))


print("Циклический сдвиг:")

S = input()
T = input()

print(cyclic_shift(S, T))
