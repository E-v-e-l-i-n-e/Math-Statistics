from scipy.optimize import minimize
import math

def MLE(funk, x, p0):
    def neg_log_lik(p):
        total = 0.0
        for i in x:
            val = funk(i, p)
            total += math.log(max(val, 1e-300))
        return -total

    return minimize(neg_log_lik, p0, method="Nelder-Mead").x


def exp_pdf(t, p):
    lam = p[0]
    if t < 0 or lam <= 0:
        return 0.0
    return lam * math.exp(-lam * t)

x = [0.4, 1.1, 0.8, 2.3, 0.6, 1.7]
p_est = MLE(exp_pdf, x, [1.0])

print("Оценка lambda:", p_est[0])
print("Точная формула n / sum(x):", len(x) / sum(x))