"""MOL-ECS-001: descriptive Figure 7E contrast; no inferential statistics."""
import json
from pathlib import Path

def analyze(rows, errors):
    early, late = sorted(rows, key=lambda row: row["time_h"])
    e = early["jwh133"] - early["vehicle"]
    l = late["jwh133"] - late["vehicle"]
    delta = l-e
    return {"effect_6h": round(e, 3), "effect_24h": round(l, 3),
            "difference_in_differences": round(delta, 3),
            "sensitivity": [{"per_mean_error": x, "lower": round(delta-4*x, 3),
                             "upper": round(delta+4*x, 3)} for x in errors],
            "ratio_of_ratios": round((late["jwh133"]/late["vehicle"])/(early["jwh133"]/early["vehicle"]), 4)}

if __name__ == "__main__":
    data=json.loads(Path(__file__).with_name("mol-ecs-001-ich-figure7e-input.json").read_text())
    result=analyze(data["rows"],data["bounds"])
    assert result["difference_in_differences"] == -0.7
    assert result["sensitivity"][1]["upper"] == -0.3
    assert result["sensitivity"][-1]["upper"] == 0.1
    print(json.dumps(result,indent=2))
