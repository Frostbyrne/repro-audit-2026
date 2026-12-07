"""Run one pre-registered reproduction spec. Writes result.json and logs.
Spec fields: id, repo, commit, python, setup (list of shell cmds), run (shell cmd), parse (regex with one group),
claim {location, metric, reported, tol_abs, tol_rel, direction}, timeout_min."""
import json, sys, subprocess, re, time, os
spec = json.load(open(sys.argv[1]))
out = {"id": spec["id"], "repo": spec["repo"], "commit": spec.get("commit"), "stage": None}
work = os.path.abspath("target")
def sh(cmd, log, timeout):
    t0 = time.time()
    with open(log, "a") as f:
        f.write(f"\n$ {cmd}\n"); f.flush()
        try:
            p = subprocess.run(cmd, shell=True, cwd=work, stdout=f, stderr=subprocess.STDOUT, timeout=timeout,
                               env={**os.environ, "CUDA_VISIBLE_DEVICES": "", "PYTHONUNBUFFERED": "1"})
            return p.returncode, time.time() - t0
        except subprocess.TimeoutExpired:
            return "timeout", time.time() - t0
budget = 60 * spec.get("timeout_min", 25)
t_start = time.time()
rc = subprocess.run(f"git clone -q https://github.com/{spec['repo']} target && cd target && git checkout -q {spec.get('commit') or 'HEAD'}", shell=True).returncode
if rc != 0:
    out["stage"] = "clone_failed"
else:
    out["stage"] = "install"
    ok = True
    for c in spec.get("setup", []):
        rc, dt = sh(c, "install.log", max(60, budget - (time.time() - t_start)))
        if rc != 0:
            ok = False; out["install_error_cmd"] = c; out["install_rc"] = rc; break
    if not ok:
        out["stage"] = "install_failed" if rc != "timeout" else "install_timeout"
    else:
        rc, dt = sh(spec["run"], "run.log", max(60, budget - (time.time() - t_start)))
        out["run_rc"] = rc; out["run_seconds"] = round(dt, 1)
        text = open("run.log", errors="ignore").read()
        m = re.findall(spec["parse"], text)
        val = None
        if m:
            try: val = float(m[-1] if isinstance(m[-1], str) else m[-1][0])
            except Exception: val = None
        out["observed"] = val
        if rc == "timeout": out["stage"] = "run_timeout"
        elif rc != 0 and val is None: out["stage"] = "run_failed"
        elif val is None: out["stage"] = "no_metric_in_output"
        else:
            c = spec["claim"]; rep = float(c["reported"])
            tol = max(float(c.get("tol_abs", 0) or 0), abs(rep) * float(c.get("tol_rel", 0) or 0))
            out["reported"] = rep; out["tolerance"] = tol; out["abs_diff"] = abs(val - rep)
            out["stage"] = "reproduced" if abs(val - rep) <= tol else "number_mismatch"
out["total_seconds"] = round(time.time() - t_start, 1)
json.dump(out, open("result.json", "w"), indent=1)
print(json.dumps(out))
