import json
import numpy as np

alphas = np.linspace(0.1, 3.0, 120)
lambdas = [0.02, 0.05, 0.1, 0.2, 0.5, 1.0]
sigmas = [0.1, 0.3, 0.5, 0.8]

records = []
for lam in lambdas:
    for sig in sigmas:
        for a in alphas:
            # Formule jouet illustrant un pic de double descente près de alpha = 1
            bias = (1.0 / (1.0 + a)) + 0.3 * lam / (1.0 + lam)
            variance = (sig**2) * (a / ((a - 1.0) ** 2 + lam))
            error = min(bias + variance, 4.0)
            records.append({
                "alpha": round(float(a), 3),
                "lambda": lam,
                "sigma": sig,
                "error": round(float(error), 4)
            })

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(records, f)

print(f"Exported {len(records)} points to data.json")