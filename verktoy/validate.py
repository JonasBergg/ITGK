import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.show = lambda *a, **k: None
from runner import run_tests
from tasks import T
ids=set()
bad=0
for t in T:
    assert t["id"] not in ids; ids.add(t["id"])
    plt.close('all')
    res = json.loads(run_tests(t["solution"], json.dumps(t["tests"])))
    fails=[r for r in res["results"] if not r["ok"]]
    if res["fatal"] or fails:
        bad+=1; print("FAIL", t["id"], res["fatal"], fails)
    plt.close("all")
    if t["starter"]:
        res2 = json.loads(run_tests(t["starter"], json.dumps(t["tests"])))
        if res2["fatal"]: print("STARTER FATAL", t["id"], res2["fatal"])
        elif all(r["ok"] for r in res2["results"]): print("STARTER PASSES", t["id"])
print(len(T), "tasks,", bad, "bad")
