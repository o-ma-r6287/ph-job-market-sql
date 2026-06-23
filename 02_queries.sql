-- Q1. Preview job postings
SELECT * FROM job_postings LIMIT 10;

-- Q2. Total postings by year
SELECT EXTRACT(YEAR FROM posted_date) AS year, COUNT(*) AS postings
FROM job_postings
GROUP BY year ORDER BY year;

-- Q3. Most common job titles
SELECT job_title, COUNT(*) AS count
FROM job_postings
GROUP BY job_title ORDER BY count DESC LIMIT 10;

-- Q4. Average salary range by concentration
SELECT concentration,
       ROUND(AVG(salary_min)) AS avg_min,
       ROUND(AVG(salary_max)) AS avg_max
FROM job_postings
WHERE salary_min IS NOT NULL
GROUP BY concentration ORDER BY avg_max DESC;

-- Q5. Remote vs hybrid vs on-site breakdown
SELECT remote_option, COUNT(*) AS count,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 1) AS pct
FROM job_postings
GROUP BY remote_option ORDER BY count DESC;

-- Q6. Postings by employer type
SELECT e.employer_type, COUNT(*) AS postings
FROM job_postings jp JOIN employers e ON jp.employer_id = e.employer_id
GROUP BY e.employer_type ORDER BY postings DESC;

-- Q7. Average salary by employer type
SELECT e.employer_type,
       ROUND(AVG(jp.salary_min)) AS avg_min,
       ROUND(AVG(jp.salary_max)) AS avg_max
FROM job_postings jp JOIN employers e ON jp.employer_id = e.employer_id
WHERE jp.salary_min IS NOT NULL
GROUP BY e.employer_type ORDER BY avg_max DESC;

-- Q8. Top 10 most required skills
SELECT skill_name, COUNT(*) AS appearances
FROM required_skills
GROUP BY skill_name ORDER BY appearances DESC LIMIT 10;

-- Q9. Most in-demand skills by concentration
SELECT jp.concentration, rs.skill_name, COUNT(*) AS count
FROM job_postings jp JOIN required_skills rs ON jp.job_id = rs.job_id
GROUP BY jp.concentration, rs.skill_name
ORDER BY jp.concentration, count DESC;

-- Q10. Degree requirements breakdown
SELECT degree_required, COUNT(*) AS count,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 1) AS pct
FROM job_postings
GROUP BY degree_required ORDER BY count DESC;

-- Q11. Which states have the most postings?
SELECT e.state, COUNT(*) AS postings
FROM job_postings jp JOIN employers e ON jp.employer_id = e.employer_id
GROUP BY e.state ORDER BY postings DESC LIMIT 10;

-- Q12. Average days to fill a role by concentration
SELECT concentration,
       ROUND(AVG(filled_date - posted_date)) AS avg_days_to_fill
FROM job_postings
WHERE filled_date IS NOT NULL
GROUP BY concentration ORDER BY avg_days_to_fill;

-- Q13. Salary gap between federal and nonprofit
SELECT e.employer_type,
       ROUND(AVG(jp.salary_max - jp.salary_min)) AS avg_salary_spread
FROM job_postings jp JOIN employers e ON jp.employer_id = e.employer_id
WHERE jp.salary_min IS NOT NULL
GROUP BY e.employer_type ORDER BY avg_salary_spread DESC;

-- Q14. Open vs filled postings by employer type
SELECT e.employer_type,
       COUNT(*) AS total,
       SUM(CASE WHEN jp.filled_date IS NOT NULL THEN 1 ELSE 0 END) AS filled,
       SUM(CASE WHEN jp.filled_date IS NULL THEN 1 ELSE 0 END) AS open,
       ROUND(SUM(CASE WHEN jp.filled_date IS NULL THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS open_pct
FROM job_postings jp JOIN employers e ON jp.employer_id = e.employer_id
GROUP BY e.employer_type ORDER BY open_pct DESC;

-- Q15. Full market summary by concentration
SELECT jp.concentration,
       COUNT(*) AS total_postings,
       ROUND(AVG(jp.salary_max)) AS avg_salary_max,
       ROUND(AVG(jp.experience_years_min), 1) AS avg_exp_required,
       SUM(CASE WHEN jp.remote_option = 'Remote' THEN 1 ELSE 0 END) AS remote_count,
       ROUND(SUM(CASE WHEN jp.remote_option = 'Remote' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS remote_pct,
       ROUND(AVG(CASE WHEN jp.filled_date IS NOT NULL THEN jp.filled_date - jp.posted_date END)) AS avg_days_to_fill
FROM job_postings jp
GROUP BY jp.concentration ORDER BY total_postings DESC;
