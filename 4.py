t_test_score = (android_mean - ios_mean) / ((android_std**2 / android_n + ios_std**2 / ios_n)**0.5)
print("Test statistic / t-score:", t_test_score)
