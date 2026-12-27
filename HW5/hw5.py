import random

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

def mean(s):
    return sum(s) / len(s)

random.seed(42)
lam = 0.5
n = 100
sample = [random.expovariate(lam) for _ in range(n)]

point_est = mean(sample)
ci_low, ci_high = bootci(mean, sample, alpha=0.05)

print(f"Точечная оценка среднего: {point_est:.4f}")
print(f"95% ДИ: [{ci_low:.4f}, {ci_high:.4f}]")