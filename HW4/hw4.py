import math

with open('sample.txt', "r", encoding="utf-8") as f:
    sample = [float(x) for x in f.read().split(",")]

n = len(sample)

# точечная оценка мат.ожидания
def math_expectation(sample):
    sum = 0
    for i in range(n):
        sum += sample[i]
    return sum / n

# точечная оценка медианы
def median(sample):
    s = sorted(sample)
    if n % 2 == 1:
        return s[n // 2]
    else:
        return (s[n // 2 - 1] + s[n // 2]) / 2

# смещенная дисперсия
def dispersion(sample, math_exp, k):
    sum = 0
    for i in range (n):
        sum += (sample[i] - math_exp)** k
    return sum / n

# несмещенная дисперсия
def undisplaced_dispersion(dispersion, n):
    return dispersion * n / (n - 1)

# СКО
def mean_square_deviation(dispersion):
    return math.sqrt(dispersion)

# несмещенный коэффициент асимметрии
def asymmetry(n, m2, m3):
    return math.sqrt(n * (n - 1)) * m3 / ((n - 2) * m2 ** 1.5) 

# несмещенный эксцесс
def excess(n, m2, m4):
    return ((n + 1) * (m4/m2**2 - 3) + 6) * ((n - 1) / ((n - 2) * (n - 3)))
    

math_exp = math_expectation(sample)
disp = dispersion(sample, math_exp, 2)
undisplaced_disp = undisplaced_dispersion(disp, n)

m2 = disp
m3 = dispersion(sample, math_exp, 3)
m4 = dispersion(sample, math_exp, 4)


print("Точечная оценка мат.ожидания:", math_exp)
print("Точечная оценка медианы:", median(sample))
print("Cмещенная дисперсия:", disp)
print("Несмещенная дисперсия:", undisplaced_disp)
print("Cмещенное СКО:", mean_square_deviation(disp))
print("Несмещенное СКО:", mean_square_deviation(undisplaced_disp))
print("Несмещенный коэффициент асимметрии:", asymmetry(n, m2, m3))
print("Несмещенный коэффициент эксцесса:", excess(n, m2, m4))









