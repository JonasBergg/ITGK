import sys, io, json, builtins, traceback, contextlib, math

_REAL_INPUT = builtins.input


class _InputUsedUp(Exception):
    pass


def _make_input(values, echo):
    vals = list(values)

    def _inp(prompt=""):
        echo.write(str(prompt))
        if not vals:
            echo.write("\n")
            raise _InputUsedUp("Programmet ba om mer input() enn testen ga det.")
        v = str(vals.pop(0))
        echo.write(v + "\n")
        return v
    return _inp


def _approx(a, b):
    try:
        import numpy as np
        if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
            try:
                a2 = np.asarray(a, dtype=float); b2 = np.asarray(b, dtype=float)
                return a2.shape == b2.shape and bool(np.allclose(a2, b2, atol=1e-6))
            except Exception:
                return False
    except ImportError:
        pass
    if isinstance(a, bool) or isinstance(b, bool):
        return a == b and type(a) == type(b)
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if isinstance(a, float) and math.isnan(a) and isinstance(b, float) and math.isnan(b):
            return True
        return abs(a - b) <= 1e-9 * max(1.0, abs(b))
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return isinstance(a, type(b)) and len(a) == len(b) and all(_approx(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return set(a.keys()) == set(b.keys()) and all(_approx(a[k], b[k]) for k in a)
    try:
        return bool(a == b)
    except Exception:
        return False


def _norm_out(s):
    return "\n".join(line.rstrip() for line in s.strip("\n").split("\n")).strip()


def _plot_lines():
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        return 0
    n = 0
    for f in plt.get_fignums():
        for ax in plt.figure(f).axes:
            n += len(ax.lines) + len(ax.patches) + len(ax.collections)
    return n


def _short(x, n=300):
    try:
        s = repr(x)
    except Exception:
        s = "<kan ikke vises>"
    return s if len(s) <= n else s[:n] + " …"


def _user_tb(e):
    tb = traceback.extract_tb(e.__traceback__)
    lines = [f for f in tb if f.filename == "<din kode>"]
    where = f" (linje {lines[-1].lineno} i koden din)" if lines else ""
    return f"{type(e).__name__}: {e}{where}"


def run_tests(user_code, tests_json):
    tests = json.loads(tests_json)
    ns = {"__name__": "__test__"}
    exp_ns = {}
    try:
        import numpy as np
        exp_ns["np"] = np
        exp_ns["array"] = np.array
    except ImportError:
        pass
    out = io.StringIO()
    builtins.input = _make_input([], out)
    try:
        with contextlib.redirect_stdout(out):
            exec(compile(user_code, "<din kode>", "exec"), ns)
    except _InputUsedUp:
        builtins.input = _REAL_INPUT
        return json.dumps({"fatal": "Koden din kaller input() utenfor en funksjon. Legg programmet i funksjonen oppgaven ber om, så kan testene gi den input.", "results": []})
    except Exception as e:
        builtins.input = _REAL_INPUT
        return json.dumps({"fatal": "Koden kunne ikke kjøres: " + _user_tb(e), "results": []})
    ns["_plot_lines"] = _plot_lines
    results = []
    for t in tests:
        buf = io.StringIO()
        builtins.input = _make_input(t.get("inputs", []), buf)
        desc = t.get("desc") or t["call"]
        res = {"desc": desc, "ok": False, "msg": ""}
        try:
            with contextlib.redirect_stdout(buf):
                if t.get("setup"):
                    exec(t["setup"], ns)
                r = eval(t["call"], ns)
            if "raises" in t:
                res["msg"] = f"Forventet at det ble utløst {t['raises']}, men fikk {_short(r)}"
            elif "expect" in t:
                exp = eval(t["expect"], exp_ns)
                res["ok"] = bool(_approx(r, exp))
                if not res["ok"]:
                    res["msg"] = f"Forventet {_short(exp)}, fikk {_short(r)}"
            elif "stdout" in t:
                got = _norm_out(buf.getvalue()); want = _norm_out(t["stdout"])
                res["ok"] = got == want
                if not res["ok"]:
                    res["msg"] = "Forventet utskrift:\n" + want + "\n\nDin utskrift:\n" + got
            elif "check" in t:
                ns["r"] = r; ns["out"] = buf.getvalue()
                res["ok"] = bool(eval(t["check"], ns))
                if not res["ok"]:
                    res["msg"] = t.get("hint") or f"Sjekken feilet. Returverdi: {_short(r)}"
            else:
                res["ok"] = True
        except _InputUsedUp as e:
            res["msg"] = str(e)
        except Exception as e:
            if "raises" in t and (type(e).__name__ == t["raises"] or t["raises"] == "Exception"):
                res["ok"] = True
            else:
                res["msg"] = "Feil under kjøring: " + _user_tb(e)
        if "stdout" in t or t.get("show_out"):
            res["out"] = buf.getvalue()[-2000:]
        results.append(res)
    builtins.input = _REAL_INPUT
    return json.dumps({"fatal": None, "results": results, "out": out.getvalue()[-3000:]})
