"""Single-process, cold-per-call wall time. The clock algorithms never cache cores."""
import json
import platform
import sys
from statistics import median
from time import perf_counter_ns
from panel import panels
from forecast import write
from ranked import HERE, Work, build, solve
from score import read, exact_maximum, time_status, lean_clock


def benchmark():
    expected = {r["case"]:r for r in read("exact-answers.csv")}
    results = []
    for index,r in enumerate(panels()):
        inputs = r.speeds
        def geometry(goal,ranked=True):
            answer = solve(r.base,r.added,goal=goal,ranked=ranked)
            return answer["status"] if goal=="strict" else answer["peak"]
        methods = dict(ranked_strict=lambda:geometry("strict"), ranked_peak=lambda:geometry("peak"),
                       lex_strict=lambda:geometry("strict",False), lex_peak=lambda:geometry("peak",False),
                       clock_strict=lambda:time_status(inputs), lean_strict=lambda:lean_clock(inputs,"strict")[0],
                       lean_peak=lambda:lean_clock(inputs,"peak")[0],
                       build_only=lambda:len(build(r.base,Work())))
        values = {name:[] for name in methods}
        names = list(methods)
        for repeat in range(5):
            shift = (index+repeat)%len(names)
            for name in names[shift:]+names[:shift]:
                start = perf_counter_ns()
                value = methods[name]()
                elapsed = perf_counter_ns()-start
                if name!="build_only":
                    target = expected[r.name]["status" if name.endswith("strict") else "peak"]
                    assert str(value)==target
                values[name].append(elapsed)
        start = perf_counter_ns()
        reference = exact_maximum(inputs)
        elapsed = perf_counter_ns()-start
        assert str(reference.value)==expected[r.name]["peak"]
        strict = solve(r.base,r.added,goal="strict")
        row = dict(case=r.name,panel=r.panel,**{k:int(median(v)) for k,v in values.items()},
                   crossing_peak=elapsed,strict_rank_inspections=len(strict["trace"]),
                   lean_strict_probes=lean_clock(inputs,"strict")[1],
                   lean_peak_probes=lean_clock(inputs,"peak")[1])
        results.append(row)
    write("timings-ns.csv",results)
    metadata = dict(python=sys.version.split()[0],platform=platform.platform(),
                    machine=platform.machine(),rows=len(results),clock="perf_counter_ns",
                    repeated=5,reference_peak_repetitions=1)
    (HERE/"timing-environment.json").write_text(json.dumps(metadata,indent=2)+"\n")
    print(metadata)


if __name__=="__main__":
    benchmark()
