"""Post-test diagnostic: let a competing pattern claim the win at the test height."""
from fractions import Fraction as Q
from math import floor
from score import D, nums, read, write
from predict import band, fits


def has_width(interval,s,d):
    # Existence of an integer lap j strictly between the open overlap bounds.
    a,b = interval
    return a<b and floor(s*a+d-1)+1 < s*b-d


def diagnose():
    cs = read("cores.csv")+read("height-cores.csv")
    ps = read("patterns.csv")+read("height-patterns.csv")
    checked = {(r["case"],r["s"]):r for r in read("height-checked.csv")}
    predictions = read("height-predictions.csv")
    reports,details = [],[]
    for c in cs:
        name,base = c["case"],nums(c["base"])
        patterns = [(int(r["pattern"]),nums(r["label"]),Q(r["height"]))
                    for r in ps if r["case"]==name]
        necessary,found = set(),set()
        for row in predictions:
            if row["case"]!=name:
                continue
            key = (name,row["s"])
            s = int(row["s"])
            winners = set(nums(checked[key]["winners"]))
            if len(winners)==1 and min(winners)>=2:
                necessary.update(winners)
            # Clamp to the enumeration floor. Labels omitted below it can never
            # compete with a demonstrated feasible window at this height.
            d = max(D,Q(row["height"]))
            closed,positive = [],[]
            for i,k,height in patterns:
                if height<d:
                    continue
                window = band(base,k,d)
                if fits(window,s,d):
                    closed.append(i)
                if has_width(window,s,d):
                    positive.append(i)
            candidates = positive if positive else closed
            idx = candidates[0] if len(candidates)==1 and candidates[0]>=2 else None
            if idx is not None:
                assert winners=={idx}
                found.add(idx)
            details.append(dict(case=name,s=s,d=d,positive=" ".join(map(str,positive)),
                                touching=" ".join(str(i) for i in closed if i not in positive),forced=idx))
        reports.append(dict(case=name,necessary=len(necessary),found=len(found)))
    write("width-summary.csv",reports)
    # Keep the decisive example compact; all other rows can be regenerated.
    print(next(r for r in details if r["case"]=="height-08" and r["s"]==59))
    challenge = next(r for r in details if r["case"]=="height-01" and r["s"]==63)
    assert challenge["positive"]=="1 2" and challenge["forced"] is None
    print("Two positive-width rivals:",challenge)
    print([(group,sum(r["necessary"] for r in reports if r["case"].startswith(group)),
           sum(r["found"] for r in reports if r["case"].startswith(group))) for group in ("fresh","height")])


if __name__=="__main__":
    diagnose()
