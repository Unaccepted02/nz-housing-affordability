"""Embed the published benchmark and verify the Power BI project."""
import argparse
import csv
import json
import math
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
PBIP = Path(__file__).resolve().parent
MODEL = PBIP / "NZ Rental Affordability.SemanticModel" / "model.bim"
SCHEMA_PREFIX = "https://developer.microsoft.com/json-schemas/"


def snapshot():
    with (ROOT / "results/affordability.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    if not rows:
        raise ValueError("No published observations")
    observations = {}
    for row in rows:
        geography = "New Zealand" if row["geo"] == "NZ" else row["geo"]
        year = int(row["year"])
        rent = float(row["weekly_rent_nzd"])
        income = float(row["annual_income_nzd"])
        key = (geography, year)
        if not geography.strip() or key in observations or not 1900 <= year <= 2100:
            raise ValueError(f"Invalid geography-year: {key}")
        if not (rent.is_integer() and income.is_integer()) or min(rent, income) <= 0 or not math.isclose(
            52 * rent / income, float(row["rent_income_ratio"]), rel_tol=1e-12
        ):
            raise ValueError(f"Invalid affordability values: {key}")
        observations[key] = (int(rent), int(income))
    return [(geo, str(year), *values) for (geo, year), values in observations.items()]


def m_text(value):
    # Escape M's escape prefix before inserting the supported control escapes.
    return '"' + value.replace("#", "#(#)").replace('"', '""').replace(
        "\r", "#(cr)"
    ).replace("\n", "#(lf)").replace("\t", "#(tab)") + '"'


def expression(rows):
    return [
        'let',
        '    Rows = #table(type table [Geography = text, #"Census year" = text, '
        '#"Weekly rent NZD" = Int64.Type, #"Annual household income NZD" = Int64.Type], {',
        ',\n'.join(
            f"        {{{m_text(geo)}, {m_text(year)}, {rent}, {income}}}"
            for geo, year, rent, income in rows
        ),
        '    })',
        'in',
        '    Rows',
    ]


def validate_schemas():
    from functools import lru_cache

    from jsonschema import validators
    from referencing import Registry, Resource

    @lru_cache
    def retrieve(uri):
        if not uri.startswith(SCHEMA_PREFIX):
            raise ValueError(f"Unexpected schema URI: {uri}")
        url = uri.replace(SCHEMA_PREFIX, "https://raw.githubusercontent.com/microsoft/json-schemas/main/")
        with urlopen(url, timeout=20) as stream:
            return Resource.from_contents(json.load(stream))

    registry = Registry(retrieve=retrieve)
    paths = [*PBIP.glob("*.pbip"), *PBIP.glob("*.Report/definition.pbir"),
             *PBIP.glob("*.Report/definition/**/*.json"), *PBIP.glob("*.SemanticModel/definition.pbism")]
    for path in sorted(paths):
        instance = json.loads(path.read_text(encoding="utf-8"))
        schema = retrieve(instance["$schema"]).contents
        validator = validators.validator_for(schema)(schema, registry=registry)
        try:
            validator.validate(instance)
        except Exception as error:
            raise ValueError(f"{path.relative_to(PBIP)}: {error}") from error
    print(f"Validated {len(paths)} project documents against Microsoft schemas.")


def validate_bindings(model):
    table = model["model"]["tables"][0]
    names = {"Column": {entry["name"] for entry in table["columns"]},
             "Measure": {entry["name"] for entry in table["measures"]}}
    for path in PBIP.glob("*.Report/definition/pages/*/visuals/*/visual.json"):
        visual = json.loads(path.read_text(encoding="utf-8"))
        if visual["name"] != path.parent.name:
            raise ValueError(f"Visual name does not match path: {path}")
        query = visual["visual"].get("query", {})
        fields = [
            projection["field"]
            for role in query.get("queryState", {}).values()
            for projection in role["projections"]
        ] + [item["field"] for item in query.get("sortDefinition", {}).get("sort", [])]
        for field in fields:
            for kind, reference in field.items():
                if (reference["Expression"]["SourceRef"]["Entity"] != table["name"]
                        or reference["Property"] not in names[kind]):
                    raise ValueError(f"Unresolved visual field: {path}: {reference}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the embedded snapshot is stale")
    parser.add_argument("--schemas", action="store_true", help="Validate project JSON against Microsoft's schema repository")
    args = parser.parse_args()
    rows = snapshot()
    model = json.loads(MODEL.read_text(encoding="utf-8"))
    source = model["model"]["tables"][0]["partitions"][0]["source"]
    current = expression(rows)
    if args.check:
        if source["expression"] != current:
            raise ValueError("Embedded data is stale. Run python powerbi/sync_snapshot.py.")
    else:
        source["expression"] = current
        MODEL.write_text(json.dumps(model, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    validate_bindings(model)
    print(f"Verified {len(rows)} census observations and visual field bindings.")
    if args.schemas:
        validate_schemas()


if __name__ == "__main__":
    main()
