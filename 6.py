pooled_std = np.sqrt(((android_n - 1) * android_std**2 + (ios_n - 1) * ios_std**2) / (android_n + ios_n - 2))
print(f"Pooled standard deviation: {pooled_std:.2f}")

cohens_d = (android_mean - ios_mean) / pooled_std
print(f"Cohen's d: {cohens_d:.2f}")

abs_d = abs(cohens_d)
if abs_d >= 1.20:   label = "Very large"
elif abs_d >= 0.80: label = "Large"
elif abs_d >= 0.50: label = "Medium"
elif abs_d >= 0.20: label = "Small"
elif abs_d >= 0.01: label = "Very small"
else:               label = "Negligible"
print(f"Effect size label: {label}")
