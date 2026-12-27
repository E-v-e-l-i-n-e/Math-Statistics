import math
import random

with open('sample.txt', "r", encoding="utf-8") as f:
    sample = [float(x) for x in f.read().split()]

n = len(sample)
sample = sorted(sample)
alpha = 0.05

# Квантили хи-квадрат для alpha = 0.05 (уровни 0.025 и 0.975) по df = n - 1
CHI2_095 = {
    5:  (0.831, 12.833),
    9:  (2.700, 19.023),
    10: (3.247, 20.483),
    14: (5.629, 26.119),
    15: (6.262, 27.488),
    19: (8.907, 32.852),
    20: (9.591, 34.170),
    29: (16.047, 45.722),
    30: (16.791, 46.979),
}

def math_expectation(sample):
    sum = 0
    for i in range(n):
        sum += sample[i]
    return sum / n

def undisplaced_dispersion(sample):
    math_exp = sum(sample) / len(sample)
    summ = 0
    for i in range (n):
        summ += (sample[i] - math_exp)** 2
    return summ / (n - 1)

def undisplaced_sko(sample):
    summ = 0
    math_exp = sum(sample) / len(sample)
    for i in range (n):
        summ += (sample[i] - math_exp)** 2
    return math.sqrt(summ / (n - 1))

def hi_kvadrat(undisp_disp):
    q_low, q_high = CHI2_095[n - 1]
    return (n - 1) * undisp_disp / q_high, (n - 1) * undisp_disp / q_low


def bootci(est, sample, alpha=0.05):

    boots = []

    for i in range(2000):
        new_sample = []
        for j in range(len(sample)):
            new_sample.append(random.choice(sample))
        boots.append(est(new_sample))
    boots = sorted(boots)

    low_idx = int(alpha / 2 * 2000)
    high_idx = int((1 - alpha / 2) * 2000) - 1

    return boots[low_idx], boots[high_idx]

math_exp = math_expectation(sample)
disp = undisplaced_dispersion(sample)
disp_left, disp_right = hi_kvadrat(disp)
sko_left, sko_right = math.sqrt(disp_left), math.sqrt(disp_right)
print("доверительный интервал для дисперсии на основе квантилей распределения 'хи-квадрат'", [disp_left, disp_right])
print("доверительный интервал для СКО на основе квантилей распределения 'хи-квадрат'", [sko_left, sko_right])

print("доверительный интервал для дисперсии с помощью метода бутстреп", bootci(undisplaced_dispersion, sample))
print("доверительный интервал для СКО с помощью метода бутстреп", bootci(undisplaced_sko, sample))

