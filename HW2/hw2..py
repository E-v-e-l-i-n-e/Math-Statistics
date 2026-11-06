import math
import matplotlib.pyplot as plt
with open('sample.txt', "r", encoding="utf-8") as f:
    sample = [float(x) for x in f.read().split()]

n = len(sample)

def math_expectation(sample):
    sum = 0
    for i in range(n):
        sum += sample[i]
    return sum / n

def dispersion(sample, math_exp):
    sum = 0
    for i in range (n):
        sum += (sample[i] - math_exp)**2
    return sum / n

def mean_square_deviation(dispersion):
    return math.sqrt(dispersion)

# выбираем ширину полосы
# правило Сильвермана
def bandwidth(mean_square_deviation):
    return 0.9 * mean_square_deviation * n ** (-1/5)

def gaussian_core(x_i, x, h):
    # нормированное расстояние между точками
    u = (x - x_i) / h
    K = math.e ** (-u**2/2) / (math.sqrt(2 * math.pi))
    return K

def kde(x):
    return sum(gaussian_core(xi, x, h) for xi in sample) / (n * h)

mean = math_expectation(sample)
disp = dispersion(sample, mean)
sigma = mean_square_deviation(disp)
h = bandwidth(sigma)

left, right = min(sample) - 3 * h, max(sample) + 3 * h
xs = [left + i * (right - left) / 400 for i in range(401)]
ys = [kde(x) for x in xs]

plt.plot(xs, ys)
plt.xlabel("x")
plt.ylabel("Плотность")
plt.title("Ядерная оценка плотности")
plt.grid(True)
plt.show()




