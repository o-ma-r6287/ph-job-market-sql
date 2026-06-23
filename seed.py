import random
import psycopg2
from datetime import date, timedelta

random.seed(42)

conn = psycopg2.connect(dbname="ph_job_market", user="omara-rahman",
                        host="localhost", port=5432)
cur = conn.cursor()

# ── Employers ─────────────────────────────────────────────────────────────────
EMPLOYERS = [
    # Federal
    ("CDC – Centers for Disease Control and Prevention", "Federal", "Georgia", "South"),
    ("NIH – National Institutes of Health", "Federal", "Maryland", "South"),
    ("FDA – Food and Drug Administration", "Federal", "Maryland", "South"),
    ("HRSA – Health Resources & Services Administration", "Federal", "Maryland", "South"),
    ("SAMHSA – Substance Abuse and Mental Health Services", "Federal", "Maryland", "South"),
    ("CMS – Centers for Medicare & Medicaid Services", "Federal", "Maryland", "South"),
    ("USAID – Global Health Bureau", "Federal", "DC", "South"),
    ("VA – Department of Veterans Affairs", "Federal", "DC", "South"),
    ("EPA – Office of Environmental Health", "Federal", "DC", "South"),
    ("BARDA – Biomedical Advanced Research", "Federal", "DC", "South"),
    ("Indian Health Service", "Federal", "Maryland", "South"),
    ("DoD – Armed Forces Health Longitudinal Technology", "Federal", "DC", "South"),
    # State / Local Gov
    ("New York City Department of Health", "State/Local Gov", "New York", "Northeast"),
    ("California Department of Public Health", "State/Local Gov", "California", "West"),
    ("Texas Department of State Health Services", "State/Local Gov", "Texas", "South"),
    ("Illinois Department of Public Health", "State/Local Gov", "Illinois", "Midwest"),
    ("Florida Department of Health", "State/Local Gov", "Florida", "South"),
    ("Washington State Department of Health", "State/Local Gov", "Washington", "West"),
    ("Massachusetts Department of Public Health", "State/Local Gov", "Massachusetts", "Northeast"),
    ("Minnesota Department of Health", "State/Local Gov", "Minnesota", "Midwest"),
    ("Michigan Department of Health and Human Services", "State/Local Gov", "Michigan", "Midwest"),
    ("Colorado Department of Public Health", "State/Local Gov", "Colorado", "West"),
    ("Philadelphia Department of Public Health", "State/Local Gov", "Pennsylvania", "Northeast"),
    ("Los Angeles County Department of Public Health", "State/Local Gov", "California", "West"),
    ("King County Public Health", "State/Local Gov", "Washington", "West"),
    ("Cook County Department of Public Health", "State/Local Gov", "Illinois", "Midwest"),
    ("North Carolina Division of Public Health", "State/Local Gov", "North Carolina", "South"),
    ("Georgia Department of Public Health", "State/Local Gov", "Georgia", "South"),
    ("Ohio Department of Health", "State/Local Gov", "Ohio", "Midwest"),
    ("Arizona Department of Health Services", "State/Local Gov", "Arizona", "West"),
    # Nonprofit
    ("PATH – Program for Appropriate Technology in Health", "Nonprofit", "Washington", "West"),
    ("Planned Parenthood Federation of America", "Nonprofit", "New York", "Northeast"),
    ("American Cancer Society", "Nonprofit", "Georgia", "South"),
    ("American Heart Association", "Nonprofit", "Texas", "South"),
    ("March of Dimes", "Nonprofit", "Virginia", "South"),
    ("Robert Wood Johnson Foundation", "Nonprofit", "New Jersey", "Northeast"),
    ("Kaiser Family Foundation", "Nonprofit", "California", "West"),
    ("Commonwealth Fund", "Nonprofit", "New York", "Northeast"),
    ("Guttmacher Institute", "Nonprofit", "New York", "Northeast"),
    ("Urban Institute – Health Policy Center", "Nonprofit", "DC", "South"),
    ("ASTHO – Assoc. of State & Territorial Health Officials", "Nonprofit", "DC", "South"),
    ("NACCHO – Natl. Assoc. of County & City Health Officials", "Nonprofit", "DC", "South"),
    ("Clinton Health Access Initiative", "Nonprofit", "Massachusetts", "Northeast"),
    ("Partners in Health", "Nonprofit", "Massachusetts", "Northeast"),
    ("Population Services International", "Nonprofit", "DC", "South"),
    # Academic
    ("Johns Hopkins Bloomberg School of Public Health", "Academic", "Maryland", "South"),
    ("Harvard T.H. Chan School of Public Health", "Academic", "Massachusetts", "Northeast"),
    ("Columbia Mailman School of Public Health", "Academic", "New York", "Northeast"),
    ("UCLA Fielding School of Public Health", "Academic", "California", "West"),
    ("UNC Gillings School of Global Public Health", "Academic", "North Carolina", "South"),
    ("Emory Rollins School of Public Health", "Academic", "Georgia", "South"),
    ("University of Michigan School of Public Health", "Academic", "Michigan", "Midwest"),
    ("University of Minnesota School of Public Health", "Academic", "Minnesota", "Midwest"),
    ("Boston University School of Public Health", "Academic", "Massachusetts", "Northeast"),
    ("George Washington Milken Institute School of Public Health", "Academic", "DC", "South"),
    ("Tulane School of Public Health and Tropical Medicine", "Academic", "Louisiana", "South"),
    ("University of Pittsburgh Graduate School of Public Health", "Academic", "Pennsylvania", "Northeast"),
    ("Yale School of Public Health", "Academic", "Connecticut", "Northeast"),
    ("University of Washington School of Public Health", "Academic", "Washington", "West"),
    # Private / Consulting
    ("McKinsey & Company – Public Sector Practice", "Private", "New York", "Northeast"),
    ("Deloitte – Health Care Division", "Private", "DC", "South"),
    ("Booz Allen Hamilton", "Private", "Virginia", "South"),
    ("RAND Corporation", "Private", "California", "West"),
    ("Abt Associates", "Private", "Massachusetts", "Northeast"),
    ("RTI International", "Private", "North Carolina", "South"),
    ("ICF – Public Health Practice", "Private", "Virginia", "South"),
    ("Mathematica Policy Research", "Private", "New Jersey", "Northeast"),
    ("Leidos Health", "Private", "Virginia", "South"),
    ("IQVIA", "Private", "North Carolina", "South"),
    ("Westat", "Private", "Maryland", "South"),
    ("Social & Scientific Systems", "Private", "Maryland", "South"),
    ("Maximus Federal Services", "Private", "Virginia", "South"),
    ("Guidehouse – Public Health", "Private", "Virginia", "South"),
]

cur.executemany(
    "INSERT INTO employers (employer_name, employer_type, state, region) VALUES (%s,%s,%s,%s)",
    EMPLOYERS
)
conn.commit()

cur.execute("SELECT employer_id, employer_type, state FROM employers")
employer_rows = cur.fetchall()

# ── Lookup tables ──────────────────────────────────────────────────────────────
CONCENTRATIONS = [
    "Epidemiology", "Biostatistics", "Health Policy",
    "Global Health", "Environmental Health", "Community Health"
]

TITLES_BY_CONC = {
    "Epidemiology": [
        "Epidemiologist I", "Epidemiologist II", "Senior Epidemiologist",
        "Field Epidemiologist", "Surveillance Epidemiologist",
        "Applied Epidemiologist", "Infectious Disease Epidemiologist",
        "Chronic Disease Epidemiologist", "COVID-19 Data Analyst",
        "Principal Epidemiologist",
    ],
    "Biostatistics": [
        "Biostatistician I", "Biostatistician II", "Senior Biostatistician",
        "Research Statistician", "Data Analyst – Public Health",
        "Principal Biostatistician", "Statistical Programmer",
        "Quantitative Research Associate", "Health Data Scientist",
    ],
    "Health Policy": [
        "Health Policy Analyst", "Senior Policy Analyst", "Health Economist",
        "Policy Research Associate", "Health Systems Analyst",
        "Medicaid Policy Analyst", "Medicare Policy Advisor",
        "Health Reform Researcher", "Legislative Health Analyst",
        "Principal Health Policy Consultant",
    ],
    "Global Health": [
        "Global Health Program Officer", "International Health Advisor",
        "Global Health Research Associate", "PEPFAR Program Coordinator",
        "Malaria Program Manager", "TB Control Specialist",
        "Maternal & Child Health Advisor", "Global Health Equity Director",
        "Country Health Systems Strengthening Advisor",
    ],
    "Environmental Health": [
        "Environmental Health Scientist", "Environmental Epidemiologist",
        "Toxicologist", "Climate & Health Researcher",
        "Industrial Hygienist", "Environmental Justice Program Manager",
        "Environmental Health Specialist", "Air Quality Research Scientist",
        "Water Safety Program Coordinator",
    ],
    "Community Health": [
        "Community Health Educator", "Health Program Manager",
        "Community Outreach Coordinator", "SNAP-Ed Health Educator",
        "Chronic Disease Prevention Specialist",
        "Community Health Worker Supervisor",
        "Health Equity Program Director", "Maternal Health Navigator",
        "Violence Prevention Program Manager",
    ],
}

DEGREES = ["MPH", "PhD", "MD/MPH", "BS/BA", "Any"]
REMOTE_OPTIONS = ["Remote", "Hybrid", "On-site"]

# Degree weights by employer type
DEGREE_WEIGHTS = {
    "Federal":        [0.35, 0.25, 0.10, 0.15, 0.15],
    "State/Local Gov":[0.40, 0.10, 0.05, 0.25, 0.20],
    "Nonprofit":      [0.35, 0.15, 0.05, 0.25, 0.20],
    "Academic":       [0.25, 0.45, 0.10, 0.10, 0.10],
    "Private":        [0.30, 0.20, 0.05, 0.20, 0.25],
}

# Salary ranges by (employer_type, degree)
SALARY_RANGES = {
    ("Federal",         "MPH"):   (72000, 125000),
    ("Federal",         "PhD"):   (95000, 145000),
    ("Federal",         "MD/MPH"):(110000, 165000),
    ("Federal",         "BS/BA"): (52000, 82000),
    ("Federal",         "Any"):   (60000, 105000),
    ("State/Local Gov", "MPH"):   (58000, 95000),
    ("State/Local Gov", "PhD"):   (75000, 115000),
    ("State/Local Gov", "MD/MPH"):(90000, 140000),
    ("State/Local Gov", "BS/BA"): (42000, 68000),
    ("State/Local Gov", "Any"):   (48000, 82000),
    ("Nonprofit",       "MPH"):   (55000, 95000),
    ("Nonprofit",       "PhD"):   (70000, 115000),
    ("Nonprofit",       "MD/MPH"):(85000, 135000),
    ("Nonprofit",       "BS/BA"): (42000, 65000),
    ("Nonprofit",       "Any"):   (48000, 80000),
    ("Academic",        "MPH"):   (60000, 100000),
    ("Academic",        "PhD"):   (80000, 145000),
    ("Academic",        "MD/MPH"):(100000, 200000),
    ("Academic",        "BS/BA"): (45000, 68000),
    ("Academic",        "Any"):   (50000, 85000),
    ("Private",         "MPH"):   (75000, 140000),
    ("Private",         "PhD"):   (95000, 175000),
    ("Private",         "MD/MPH"):(120000, 220000),
    ("Private",         "BS/BA"): (55000, 90000),
    ("Private",         "Any"):   (65000, 115000),
}

# Remote weights by employer_type
REMOTE_WEIGHTS = {
    "Federal":         [0.10, 0.45, 0.45],
    "State/Local Gov": [0.05, 0.30, 0.65],
    "Nonprofit":       [0.25, 0.45, 0.30],
    "Academic":        [0.10, 0.40, 0.50],
    "Private":         [0.35, 0.45, 0.20],
}

# Skills by category
SKILLS = {
    "Software": [
        ("SAS", 0.45), ("R", 0.50), ("Python", 0.40), ("Stata", 0.30),
        ("SPSS", 0.20), ("SQL", 0.35), ("ArcGIS", 0.20), ("QGIS", 0.12),
        ("Tableau", 0.30), ("Power BI", 0.20), ("Excel", 0.55),
        ("REDCap", 0.25), ("SUDAAN", 0.12), ("SaTScan", 0.10),
        ("Epi Info", 0.15), ("NVivo", 0.10), ("Atlas.ti", 0.08),
    ],
    "Statistical": [
        ("Regression analysis", 0.55), ("Survey design", 0.35),
        ("Meta-analysis", 0.25), ("Survival analysis", 0.30),
        ("Bayesian methods", 0.15), ("Machine learning", 0.22),
        ("Spatial analysis", 0.20), ("Time series analysis", 0.18),
        ("Qualitative research methods", 0.25),
        ("Mixed methods research", 0.20), ("Causal inference", 0.18),
        ("Epidemiologic methods", 0.40),
    ],
    "Communication": [
        ("Grant writing", 0.40), ("Scientific writing", 0.55),
        ("Public speaking", 0.35), ("Policy brief writing", 0.30),
        ("Data visualization", 0.35), ("Health communication", 0.30),
        ("Technical report writing", 0.40), ("Media relations", 0.12),
        ("Community engagement", 0.30),
    ],
    "Leadership": [
        ("Project management", 0.45), ("Team leadership", 0.35),
        ("Stakeholder engagement", 0.30), ("Budget management", 0.25),
        ("Strategic planning", 0.22), ("Mentorship", 0.18),
        ("Program evaluation", 0.40), ("Partnership development", 0.25),
    ],
    "Clinical": [
        ("EMR/EHR proficiency", 0.15), ("IRB protocols", 0.30),
        ("Clinical trial management", 0.20), ("Medical terminology", 0.20),
        ("Patient-centered care", 0.12), ("Infection control", 0.10),
        ("Laboratory methods", 0.12), ("Outbreak investigation", 0.22),
    ],
}

# Skill category weights by concentration
SKILL_CAT_WEIGHTS_BY_CONC = {
    "Epidemiology":       {"Software": 0.30, "Statistical": 0.35, "Communication": 0.15, "Leadership": 0.10, "Clinical": 0.10},
    "Biostatistics":      {"Software": 0.40, "Statistical": 0.40, "Communication": 0.10, "Leadership": 0.05, "Clinical": 0.05},
    "Health Policy":      {"Software": 0.15, "Statistical": 0.20, "Communication": 0.35, "Leadership": 0.25, "Clinical": 0.05},
    "Global Health":      {"Software": 0.15, "Statistical": 0.15, "Communication": 0.30, "Leadership": 0.30, "Clinical": 0.10},
    "Environmental Health":{"Software": 0.25, "Statistical": 0.30, "Communication": 0.20, "Leadership": 0.15, "Clinical": 0.10},
    "Community Health":   {"Software": 0.15, "Statistical": 0.15, "Communication": 0.35, "Leadership": 0.25, "Clinical": 0.10},
}

def weighted_choice(options, weights):
    r = random.random() * sum(weights)
    upto = 0
    for o, w in zip(options, weights):
        upto += w
        if r <= upto:
            return o
    return options[-1]

def rand_date(start, end):
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))

START = date(2022, 1, 1)
END   = date(2024, 12, 31)

# ── Generate 500 job postings ─────────────────────────────────────────────────
job_rows  = []
skill_rows = []

for _ in range(500):
    emp_id, emp_type, emp_state = random.choice(employer_rows)
    conc   = random.choice(CONCENTRATIONS)
    title  = random.choice(TITLES_BY_CONC[conc])
    degree = weighted_choice(DEGREES, DEGREE_WEIGHTS[emp_type])

    sal_lo, sal_hi = SALARY_RANGES[(emp_type, degree)]
    # Round to nearest $1k
    s_min = round(random.randint(sal_lo, int((sal_lo + sal_hi) / 2)) / 1000) * 1000
    s_max = round(random.randint(s_min, sal_hi) / 1000) * 1000
    if s_max <= s_min:
        s_max = s_min + random.choice([5000, 8000, 10000, 15000, 20000])

    exp_by_degree = {"PhD": (2, 8), "MD/MPH": (2, 10), "MPH": (0, 7),
                     "BS/BA": (0, 5), "Any": (0, 6)}
    exp_lo, exp_hi = exp_by_degree[degree]
    exp = random.randint(exp_lo, exp_hi)

    remote = weighted_choice(REMOTE_OPTIONS, REMOTE_WEIGHTS[emp_type])

    posted = rand_date(START, END)
    # ~60% of jobs filled, higher rate for older postings
    days_old = (END - posted).days
    fill_prob = min(0.90, 0.30 + (days_old / 1095) * 0.65)
    if random.random() < fill_prob:
        fill_lag = random.randint(14, 120)
        filled = posted + timedelta(days=fill_lag)
        if filled > END:
            filled = None
    else:
        filled = None

    job_rows.append((emp_id, title, conc, degree, exp, s_min, s_max, remote,
                     posted, filled))

cur.executemany(
    """INSERT INTO job_postings
       (employer_id, job_title, concentration, degree_required,
        experience_years_min, salary_min, salary_max, remote_option,
        posted_date, filled_date)
       VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
    job_rows
)
conn.commit()

cur.execute("SELECT job_id, concentration FROM job_postings ORDER BY job_id")
job_ids = cur.fetchall()

# ── Generate skills (2–5 per job) ─────────────────────────────────────────────
for job_id, conc in job_ids:
    cat_weights = SKILL_CAT_WEIGHTS_BY_CONC[conc]
    n_skills = random.randint(2, 5)
    chosen = set()
    for _ in range(n_skills):
        # Pick category
        cat = weighted_choice(list(cat_weights.keys()),
                              list(cat_weights.values()))
        skill_pool = SKILLS[cat]
        names, probs = zip(*skill_pool)
        skill = weighted_choice(names, probs)
        if (cat, skill) not in chosen:
            chosen.add((cat, skill))
            skill_rows.append((job_id, skill, cat))

cur.executemany(
    "INSERT INTO required_skills (job_id, skill_name, skill_category) VALUES (%s,%s,%s)",
    skill_rows
)
conn.commit()

# ── Row counts ────────────────────────────────────────────────────────────────
print("\nRow counts:")
for table in ["employers", "job_postings", "required_skills"]:
    cur.execute(f"SELECT COUNT(*) FROM {table}")
    print(f"  {table:<20} {cur.fetchone()[0]:>5} rows")

cur.close()
conn.close()
print("\nDone.")
