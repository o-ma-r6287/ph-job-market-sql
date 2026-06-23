# Public Health Job Market Explorer

SQL analysis of 500 simulated public health job postings (2022–2024) across federal, state, nonprofit, academic, and private employers. Models real job market structure for MPH and public health professionals.

## Key Findings

- **Epidemiology roles pay the most (avg $100k max) and fill the fastest (65 days)**
- **Private and Federal employers pay ~$30k more on average than State/Local Gov and Nonprofit**
- **Community Health has the highest remote flexibility at 24% of postings**
- **Uninsured rate climbs to 35.4% for the lowest income tier vs 10.3% for highest earners**

## SQL Concepts Covered

`SERIAL` · Multi-table `JOIN`s · Window functions (`SUM OVER`) · `EXTRACT` · Date arithmetic · `CASE` statements · Subqueries · `NULL` handling

## Project Structure

| File | Description |
|------|-------------|
| `01_schema.sql` | Table definitions for `employers`, `job_postings`, `required_skills` |
| `02_queries.sql` | 15 analytical queries covering salary, skills, employer type, remote work, and time-to-fill |
| `seed.py` | Python script to populate the database with 500 epidemiologically-weighted job postings |

## Setup

**Prerequisites:** PostgreSQL, Python 3, psycopg2-binary

```bash
# Create the database
psql -U <user> -c "CREATE DATABASE ph_job_market;"

# Apply schema
psql -U <user> -d ph_job_market -f 01_schema.sql

# Seed data (uses random.seed(42) for reproducibility)
pip install psycopg2-binary
python seed.py

# Run queries
psql -U <user> -d ph_job_market -f 02_queries.sql
```

## Dataset Overview

| Dimension | Detail |
|-----------|--------|
| Total postings | 500 (2022–2024) |
| Employer types | Federal, State/Local Gov, Nonprofit, Academic, Private |
| Concentrations | Epidemiology, Biostatistics, Health Policy, Global Health, Environmental Health, Community Health |
| Degree levels | MPH, PhD, MD/MPH, BS/BA, Any |
| Skill categories | Software, Statistical, Communication, Leadership, Clinical |
| Skills tracked | SAS, R, Python, Stata, SQL, ArcGIS, Tableau, REDCap, regression, meta-analysis, grant writing, and 20+ more |
