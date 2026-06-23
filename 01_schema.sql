-- Public Health Job Market Explorer – Database Schema

CREATE TABLE employers (
    employer_id   SERIAL PRIMARY KEY,
    employer_name TEXT NOT NULL,
    employer_type TEXT NOT NULL,  -- 'Federal', 'State/Local Gov', 'Nonprofit', 'Academic', 'Private'
    state         TEXT NOT NULL,
    region        TEXT NOT NULL
);

CREATE TABLE job_postings (
    job_id               SERIAL PRIMARY KEY,
    employer_id          INTEGER REFERENCES employers(employer_id),
    job_title            TEXT NOT NULL,
    concentration        TEXT NOT NULL,  -- 'Epidemiology', 'Biostatistics', 'Health Policy', 'Global Health', 'Environmental Health', 'Community Health'
    degree_required      TEXT NOT NULL,  -- 'MPH', 'PhD', 'MD/MPH', 'BS/BA', 'Any'
    experience_years_min INTEGER NOT NULL,
    salary_min           INTEGER,
    salary_max           INTEGER,
    remote_option        TEXT NOT NULL,  -- 'Remote', 'Hybrid', 'On-site'
    posted_date          DATE NOT NULL,
    filled_date          DATE
);

CREATE TABLE required_skills (
    skill_id       SERIAL PRIMARY KEY,
    job_id         INTEGER REFERENCES job_postings(job_id),
    skill_name     TEXT NOT NULL,
    skill_category TEXT NOT NULL  -- 'Software', 'Statistical', 'Communication', 'Leadership', 'Clinical'
);
