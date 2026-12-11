import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tasks import T
from quiz import Q
from theory import TOPICS, CHEAT
for i, q in enumerate(Q):
    q["id"] = f"q{i}"
    q.pop("verify", None)
for t in T:
    t.pop("_", None)
runner = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "runner.py")).read()
topics = [dict(id=t["id"], nr=t["nr"], title=t["title"], refs=t["refs"], kan=t["kan"], html=t["html"], examples=[dict(title=a, code=b) for a, b in t["examples"]]) for t in TOPICS]
out = "// Generert fra tasks.py, quiz.py og theory.py\n"
out += "window.TASKS = " + json.dumps(T, ensure_ascii=False) + ";\n"
out += "window.QUIZ = " + json.dumps(Q, ensure_ascii=False) + ";\n"
out += "window.TOPICS = " + json.dumps(topics, ensure_ascii=False) + ";\n"
out += "window.CHEAT = " + json.dumps(CHEAT, ensure_ascii=False) + ";\n"
out += "window.RUNNER_PY = " + json.dumps(runner, ensure_ascii=False) + ";\n"
os.makedirs(sys.argv[1], exist_ok=True)
open(os.path.join(sys.argv[1], "data.js"), "w").write(out)
print(len(T), len(Q), len(topics), len(out))
