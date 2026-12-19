CREATE TABLE rent (
    geo TEXT NOT NULL CHECK (length(trim(geo)) > 0),
    year INTEGER NOT NULL CHECK (year BETWEEN 1900 AND 2100),
    nzd REAL NOT NULL CHECK (nzd > 0),
    PRIMARY KEY (geo, year)
) STRICT;

CREATE TABLE income (
    geo TEXT NOT NULL CHECK (length(trim(geo)) > 0),
    year INTEGER NOT NULL CHECK (year BETWEEN 1900 AND 2100),
    nzd REAL NOT NULL CHECK (nzd > 0),
    PRIMARY KEY (geo, year)
) STRICT;

CREATE VIEW affordability AS
SELECT geo, year, rent.nzd AS weekly_rent_nzd,
       income.nzd AS annual_income_nzd,
       52.0 * rent.nzd / income.nzd AS rent_income_ratio
FROM rent JOIN income USING (geo, year);
