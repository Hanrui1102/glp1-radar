CREATE TABLE trial (
    nct_id TEXT PRIMARY KEY, label TEXT UNIQUE NOT NULL, title TEXT NOT NULL,
    sponsor TEXT NOT NULL, enrollment INTEGER NOT NULL CHECK(enrollment > 0),
    enrollment_type TEXT NOT NULL, last_update TEXT NOT NULL
);
CREATE TABLE primary_outcome (
    nct_id TEXT REFERENCES trial, position INTEGER, measure TEXT NOT NULL,
    time_frame TEXT, PRIMARY KEY(nct_id, position)
);
CREATE TABLE trial_country (
    nct_id TEXT REFERENCES trial, country TEXT, PRIMARY KEY(nct_id, country)
);
