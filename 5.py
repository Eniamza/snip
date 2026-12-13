degrees_of_freedom = android_n + ios_n - 2
print("Degrees of freedom:", degrees_of_freedom)

p_value = 2*(1-t.cdf(abs(t_test_score), df=degrees_of_freedom))
print(f"p-value (two-tailed): {p_value:.4f}")

alpha = 0.05

print("Decision:", "Reject H0" if p_value < alpha else "Fail to reject H0")
