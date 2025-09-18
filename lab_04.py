import numpy as np
from scipy import stats
from statsmodels.stats.weightstats import ztest

alpha = 0.05
industry_standard_salary = 50000

print("--- Statistical Analysis of Employee Salaries ---")

print("\n### Part 1: Small Sample Analysis (t-test) ###")
salaries_t_test = [52000, 48000, 50500, 53500, 51000, 49500, 54000, 50000, 52500, 51500]
sample_mean_t = np.mean(salaries_t_test)

t_statistic, p_value_two_tailed_t = stats.ttest_1samp(a=salaries_t_test, popmean=industry_standard_salary)

print(f"\nSample Mean Salary: ${sample_mean_t:.2f}")

print("\n[Question 1] Does the average salary differ from $50,000?")
print(f"P-value: {p_value_two_tailed_t:.4f}")
if p_value_two_tailed_t < alpha:
    print("Conclusion: Yes, the difference is statistically significant. We reject the null hypothesis.")
else:
    print("Conclusion: No, the difference is not statistically significant. We fail to reject the null hypothesis.")

print("\n[Question 2] Is the average salary less than $50,000?")
if sample_mean_t < industry_standard_salary and p_value_two_tailed_t / 2 < alpha:
    print(f"Conclusion: Yes, the average salary (${sample_mean_t:.2f}) is statistically less than ${industry_standard_salary}.")
else:
    print(f"Conclusion: No, the average salary (${sample_mean_t:.2f}) is not statistically less than ${industry_standard_salary}.")


print("\n\n### Part 2: Large Sample Analysis (Z-test) ###")
salaries_z_test = [
    51000, 52000, 49500, 50500, 50000, 51500, 49000, 52500, 53000, 50000,
    51000, 49500, 50500, 50000, 51500, 49000, 52500, 53000, 50000, 51000,
    52000, 49500, 50500, 50000, 51500, 49000, 52500, 53000, 50000, 51000
]
sample_mean_z = np.mean(salaries_z_test)

z_statistic, p_value_two_tailed_z = ztest(x1=salaries_z_test, value=industry_standard_salary)

print(f"\nSample Mean Salary: ${sample_mean_z:.2f}")
print("\n[Question 1] Does the average salary differ from $50,000?")
print(f"P-value: {p_value_two_tailed_z:.4f}")
if p_value_two_tailed_z < alpha:
    print("Conclusion: Yes, the difference is statistically significant. We reject the null hypothesis.")
else:
    print("Conclusion: No, the difference is not statistically significant. We fail to reject the null hypothesis.")

print("\n[Question 2] Is the average salary greater than $50,000?")
if z_statistic > 0 and (p_value_two_tailed_z / 2) < alpha:
    print(f"Conclusion: Yes, the average salary (${sample_mean_z:.2f}) is statistically greater than ${industry_standard_salary}.")
else:
    print(f"Conclusion: No, the average salary (${sample_mean_z:.2f}) is not statistically greater than ${industry_standard_salary}.")