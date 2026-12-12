# Analysis Preregistration Plan: Academic Support & Exam Performance

## 1. Study Overview & Falsifiable Research Question
* **Research Question:** Among secondary school students, does completing a structured test-preparation program significantly increase exam scores compared to students who do not complete test preparation?
* **Date Locked:** December 12, 2026 (Prior to inspecting empirical outcome distributions)

## 2. PECO Framework (Population, Exposure, Comparator, Outcome, Window)
* **Population (N ≈ 1,000):** Secondary-level students recorded in the public Student Performance dataset.
* **Exposure / Intervention:** Completion of a formal test-preparation course (`test_prep = "completed"`).
* **Comparator:** No completion of a formal test-preparation course (`test_prep = "none"`).
* **Primary Outcome:** Continuous composite exam score (0–100 scale) calculated as the unweighted mean of Mathematics, Reading, and Writing scores.
* **Secondary Outcomes:** Individual subject scores (Mathematics, Reading, Writing) across parental education levels.
* **Observation Window:** Single cross-sectional academic assessment period.

## 3. Hypotheses
* **Null Hypothesis (H0):** There is no statistically significant difference in mean composite exam scores between students who completed the test-preparation course and those who did not.
* **Alternative Hypothesis (H1):** Students who completed the test-preparation course achieve significantly higher mean composite exam scores than those who did not (alpha = 0.05).

## 4. Exclusion Rules & Data Cleaning
1. **Missing Values:** Records missing values in `test_prep` or any exam score column will be excluded via listwise deletion.
2. **Range Validity:** Any score recorded outside [0, 100] will be flagged as a data entry error and removed prior to analysis.
3. **Duplicate Records:** Exact duplicate student rows will be deduplicated, retaining the first occurrence.

## 5. Transformations & Derived Variables
* `composite_score`: Arithmetic mean of `math_score`, `reading_score`, and `writing_score` (rounded to 2 decimal places).
* `test_prep_binary`: Binary indicator where `1 = completed` and `0 = none`.

## 6. Statistical Tests, Effect Sizes & Robustness Checks
* **Assumption Checks:** Normality assessed via Shapiro-Wilk test and Q-Q plots; homogeneity of variance assessed via Levene's test.
* **Primary Hypothesis Test:** Two-sample independent Welch's t-test.
* **Non-Parametric Fallback:** Mann-Whitney U test if severe non-normality is detected.
* **Effect Size Metrics:** Cohen's d for two-group comparisons; Eta-squared for ANOVA.
* **Robustness Checks:** Re-running analysis excluding extreme outliers (|z| > 3) and evaluating each subject independently.
