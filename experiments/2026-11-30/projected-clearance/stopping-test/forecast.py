"""Record all geometric calls before any full-race verification."""
import csv
from pathlib import Path
from panel import panels
from ranked import highest, solve

HERE = Path(__file__).resolve().parent


def write(name, rows):
    with (HERE/name).open("w",newline="") as stream:
        writer = csv.DictWriter(stream,rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def packed(items):
    return " ".join(str(x) for x in items)


def run():
    races = panels()
    forecasts, edits = [], []
    for r in races:
        one = solve(r.base,r.added,cap=1,test_limit=12000)
        four = solve(r.base,r.added,cap=4,test_limit=12000)
        full = solve(r.base,r.added)
        lex = solve(r.base,r.added,ranked=False)
        assert (lex["status"],lex["peak"])==(full["status"],full["peak"])
        winner = next(((k,j) for k,v,j,_ in full["trace"] if v==full["peak"]),None)
        work = full["work"]
        forecasts.append(dict(case=r.name,panel=r.panel,base=packed(r.base),added=r.added,
                              one_status=one["status"],one_peak=one["peak"],
                              four_status=four["status"],four_peak=four["peak"],
                              four_work=four["work"].tests,full_status=full["status"],
                              full_peak=full["peak"],columns=full["columns"],
                              inspected=len(full["trace"]),lex_inspected=len(lex["trace"]),
                              restored_labels=sum(row[3] for row in full["trace"]),
                              base_tests=full["base_work"],all_tests=work.tests,
                              reflect_tests=work.reflected,sorted_items=work.sorted_items,
                              sort_comparisons=work.rank_comparisons,
                              winning_base=packed(winner[0]) if winner else "",
                              winning_lap=winner[1] if winner else None))
        if r.panel not in ("edits","structured") or not r.name.endswith("a"):
            continue
        top,a = highest(r.base,r.added)
        same_top,b = highest(r.base,r.added+1)
        assert top==same_top and [v[0] for v in a]==[v[0] for v in b]
        fits_a = any(v[3] is not None for v in a)
        fits_b = any(v[3] is not None for v in b)
        call = {(True,True):"tie",(True,False):"a>b",(False,True):"b>a",
                (False,False):"abstain"}[fits_a,fits_b]
        def intervals(rows):
            return " | ".join(f"{lo},{hi}" for _,lo,hi,_ in rows)
        edits.append(dict(pair=r.name[:-1],panel=r.panel,base=packed(r.base),
                          speed_a=r.added,speed_b=r.added+1,ceiling=top,
                          base_labels=" | ".join(packed(v[0]) for v in a),
                          ranges_a=intervals(a),ranges_b=intervals(b),call=call))
    write("predictions.csv",forecasts)
    write("edit-predictions.csv",edits)


if __name__=="__main__":
    run()
