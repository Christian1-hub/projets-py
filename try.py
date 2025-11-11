from scipy.stats import norm

mu = 35     # moyenne
sigma = 10  # écart-type

# Probabilité que X soit entre 30 et 40
p = norm.cdf(40, mu, sigma) - norm.cdf(30, mu, sigma)
print(f"Probabilité : {p:.3f}")  # ~ 0.383

