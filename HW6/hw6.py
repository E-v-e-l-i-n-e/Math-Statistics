import math

with open('sample.txt', "r", encoding="utf-8") as f:
    sample = [float(x) for x in f.read().split()]

n = len(sample)
alpha = 0.05

print("Выберите доверительный интервал")
print("1. асимптотический доверительный интервал на квантилях стандартного нормального закона распределения")
print("2. доверительный интервал на коэффициентах Стьюдента")
print("3. доверительный интервал Хора-Хора для ограниченных распределений")

number = int(input())
def math_expectation(sample):
    sum = 0
    for i in range(n):
        sum += sample[i]
    return sum / n

def undisplaced_sko(sample, math_exp):
    sum = 0
    for i in range (n):
        sum += (sample[i] - math_exp)** 2
    return math.sqrt(sum / (n - 1))

# Константы квантилей для alpha = 0.05 
Z_095 = 1.95996
T_TABLE_095 = {
    1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571,
    6: 2.447,  7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228,
    11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131,
    20: 2.086, 25: 2.060, 30: 2.042, 60: 2.000, 120: 1.980,
}

def normal():
    x_mean = math_expectation(sample)
    s = undisplaced_sko(sample, x_mean)
    eps = Z_095 * s / math.sqrt(n)
    return x_mean - eps, x_mean + eps

def student():
    x_mean = math_expectation(sample)
    s = undisplaced_sko(sample, x_mean)
    t_val = T_TABLE_095[n - 1]
    eps = t_val * s / math.sqrt(n)
    return x_mean - eps, x_mean + eps

def hora_hora(a=1, b=10):
    x_mean = math_expectation(sample)
    eps = (b - a) * math.sqrt(math.log(2 / alpha) / (2 * n ))
    return x_mean - eps, x_mean + eps

if number == 3:
    print(hora_hora(min(sample), max(sample)))
elif number == 2:
    print(student())
elif number == 1:
    print(normal())