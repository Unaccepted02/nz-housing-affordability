from pathlib import Path
import csv

root = Path(__file__).resolve().parents[1]


def read(name):
    with (root / "results" / name).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def bar(name, amount, label, shade="#00877b"):
    return f'<div class="bar">{name}<b>{label}</b><div><i style="width:{amount}%;background:{shade}"></i></div></div>'


def line(xs, ys, ticks, scale, form):
    x = lambda i: 83 + 461 * (xs[i] - xs[0]) / (xs[-1] - xs[0])
    y = lambda v: 198 - 151 * (v - ticks[0]) / (ticks[-1] - ticks[0])
    g = '<svg viewBox="0 0 620 242">'
    for t in ticks:
        g += f'<path d="M56 {y(t)}H564" stroke="#dce4e6"/><text x="45" y="{y(t)+5}" text-anchor="end">{scale(t)}</text>'
    g += (
        '<polyline fill="none" stroke="#00877b" stroke-width="4" stroke-linejoin="round" points="'
        + " ".join(f"{x(i)},{y(v)}" for i, v in enumerate(ys))
        + '"/>'
    )
    for i, v in enumerate(ys):
        if len(xs) < 5 or i in [0, 6, 12, len(xs) - 1]:
            label = (
                xs[i]
                if len(xs) < 5
                else ["Jan 2017", "Jul 2017", "Jan 2018", "Aug 2018"][
                    [0, 6, 12, len(xs) - 1].index(i)
                ]
            )
            g += f'<text x="{x(i)}" y="229" text-anchor="middle">{label}</text>'
        if len(xs) < 5 or v == max(ys):
            g += f'<circle cx="{x(i)}" cy="{y(v)}" r="6" fill="#00877b"/><text class="value" x="{x(i)}" y="{y(v)-15}" text-anchor="middle">{form(v)}</text>'
    return g + "</svg>"


data = read("changes.csv")
nz = sorted([r for r in data if r["geo"] == "NZ"], key=lambda r: r["year"])
last = nz[-1]
brand = "NZ HOUSING   /   CENSUS"
title = "New Zealand rental affordability"
period = "2023 national snapshot"
cards = [
    ("Median weekly rent", f"NZ$ {int(last['weekly_rent_nzd']):,}"),
    ("Median household income", f"NZ$ {int(last['annual_income_nzd']):,}"),
    ("Rent-to-income ratio", f"{float(last['rent_income_ratio']):.1%}"),
    ("Change since 2018", f"+{float(last['change_pp']):.2f} pp"),
]
plot = line(
    [int(r["year"]) for r in nz],
    [100 * float(r["rent_income_ratio"]) for r in nz],
    [22.5, 23, 23.5, 24, 24.5],
    lambda t: f"{t:g}%",
    lambda v: f"{v:.1f}%",
)
left = "National rent-to-income ratio"
sub = "Median weekly rent × 52 ÷ median annual household income"
right = "2023 comparison"
detail = "National benchmark and two regions  /  0–30% scale"
bars = "".join(
    bar(
        "New Zealand" if r["geo"] == "NZ" else r["geo"],
        float(r["rent_income_ratio"]) * 100 / 0.3,
        f"{float(r['rent_income_ratio']):.1%}",
        "#193a52" if r["geo"] == "NZ" else "#00877b",
    )
    for r in sorted(data, key=lambda r: -float(r["rent_income_ratio"]))
    if r["year"] == last["year"]
)
note = "Compare renter incomes by income band before targeting assistance."
footer = "Source: Stats NZ census releases  ·  Income includes all tenures. This ratio of medians cannot measure individual housing stress."
html = (
    """<!doctype html><html lang="en"><meta charset="utf-8"><title>"""
    + title
    + """</title><style>
*{box-sizing:border-box}body{margin:0;background:#eef3f4;color:#143246;font:17px 'Segoe UI',sans-serif}main{max-width:1280px;margin:auto;padding:34px 42px}header{color:#00756c;font-size:15px;font-weight:700;letter-spacing:2px}header span,b{float:right;letter-spacing:0}h1{font-size:40px;margin:4px 0 23px;letter-spacing:-1px}section{display:grid;grid-template-columns:1fr 1.4fr 1.2fr 1.1fr;gap:15px;margin-bottom:18px}article{padding:18px 22px;background:white;border-radius:10px;box-shadow:0 2px 4px #16324709}strong{display:block;font-size:30px;margin-top:4px}section+section{grid-template-columns:1.44fr 1fr}h2{font-size:23px;margin:0 0 4px}small,footer,text{font-size:15px;color:#486174;fill:#486174}.value{fill:#00655d;font-weight:bold}svg{display:block;width:100%;margin-top:12px}.bar{margin-top:17px}.bar div{margin-top:7px;background:#e9eef1;border-radius:4px}i{display:block;height:11px;border-radius:4px}p{border-top:1px solid #d9e2e3;margin:19px 0 0;padding-top:13px;font-size:16px;line-height:1.4}footer{padding:0 2px}@media(max-width:950px){section,section+section{grid-template-columns:1fr}main{padding:18px}header span{display:block;float:none}}
</style><main>"""
)
html += (
    f"<header><span>{period}</span>{brand}</header><h1>{title}</h1><section>"
    + "".join(f"<article>{k}<strong>{v}</strong></article>" for k, v in cards)
    + "</section>"
)
html += f"<section><article><h2>{left}</h2><small>{sub}</small>{plot}</article><article><h2>{right}</h2><small>{detail}</small>{bars}<p>{note}</p></article></section><footer>{footer}</footer></main></html>"
(root / "docs/dashboard.html").write_text(html, encoding="utf-8")
