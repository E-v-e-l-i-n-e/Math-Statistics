import math

with open('sample.txt', "r", encoding="utf-8") as f:
    sample = [float(x) for x in f.read().split()]

n = len(sample)
sample = sorted(sample)
alpha = 0.05

print("Выберите доверительный интервал")
print("1. асимптотический доверительный интервал на квантилях стандартного нормального закона распределения")
print("2. доверительный интервал с точными границами, построенными на квантилях бета-распределения")

number = int(input())

# Константы квантилей для alpha
Z_CONSTS = {
    0.10: 1.64485,
    0.05: 1.95996,
    0.01: 2.57583,
}
q = float(input("Введите вероятность q (от 0 до 1): "))
if not (0 < q < 1):
    raise ValueError("q должно быть строго между 0 и 1")

def normal(q, sample, alpha = 0.05):
    L = math.floor(n * q - Z_CONSTS[alpha] * math.sqrt(n * q * (1 - q)))
    U = math.ceil(n * q + Z_CONSTS[alpha] * math.sqrt(n * q * (1 - q)))
    if L < 1: L = 1
    if U > n: U = n
    return sample[L - 1], sample[U - 1]

def beta(q, sample, alpha = 0.05):
    # Вероятности биномиального распределения для k = 0, 1, ..., n
    pmf = [math.comb(n, k) * (q ** k) * ((1 - q) ** (n - k)) for k in range(n + 1)]
    L = 1
    s = 0.0
    for i in range(n):
        s += pmf[i]
        if s <= alpha / 2:
            L = i + 1
        else:
            break
    U = n
    s = 0.0
    for i in range(n, 0, -1):
        s += pmf[i]
        if s <= alpha / 2:
            U = i
        else:
            break
    return sample[L - 1], sample[U - 1]


if number == 1:
    print(normal(q, sample, alpha=0.05))
elif number == 2:
    print(beta(q, sample))
