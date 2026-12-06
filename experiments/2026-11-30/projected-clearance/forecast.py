"""Write the preregistered prediction without using a time checker."""
import json
from projection import HERE, THRESHOLD, deepest_column, depth, fresh


def forecast():
    speeds = fresh()
    center_label = tuple((v-1)//2 for v in speeds)
    entries = [("center",center_label,depth(speeds,center_label))]
    column = deepest_column(speeds)
    if column is not None:
        entries.append(("one_column",*column))
    best = max(row[2] for row in entries)
    return dict(speeds=speeds, observer=0, required=str(THRESHOLD),
                points=[dict(rule=rule,label=k,depth=str(d)) for rule,k,d in entries],
                certified_at_least=str(best) if best>0 else None,
                call="EXCEEDS" if best>THRESHOLD else "EQUALS")


if __name__=="__main__":
    record = json.dumps(forecast(),indent=2)+"\n"
    (HERE/"prediction.json").write_text(record)
    print(record)
