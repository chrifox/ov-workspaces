#!/usr/bin/env python3
"""Usage: ticket_costs.py [project=lumb] [last_n_tickets=25] [-v ticket]
Weighted cost units (relative to 1 input token): in 1, out 5, cache_read 0.1, cache_write 1.25."""
import json, os, sys, glob, collections, re
RUNS = os.path.expanduser("~/ov-workspace/.cache/runs")
W = dict(i=1, o=5, r=0.1, w=1.25)

def meta(d):
    m = {}
    for l in open(os.path.join(d, "meta"), encoding="utf8"):
        k, _, v = l.partition("=")
        m[k.strip()] = v.strip().strip('"')
    return m

def parse(path):
    msgs, tools, ids, res = {}, collections.Counter(), {}, collections.Counter()
    reads = collections.Counter()
    for l in open(path, encoding="utf8", errors="replace"):
        try: ev = json.loads(l)
        except ValueError: continue
        t = ev.get("type")
        if t == "assistant":
            m = ev["message"]; u = m.get("usage", {})
            msgs[m.get("id") or len(msgs)] = (u.get("input_tokens", 0), u.get("output_tokens", 0),
                u.get("cache_read_input_tokens", 0), u.get("cache_creation_input_tokens", 0))
            for c in m.get("content", []):
                if c.get("type") == "tool_use":
                    ids[c["id"]] = c["name"]; tools[c["name"]] += 1
                    if c["name"] == "Read": reads[c["input"].get("file_path", "?")] += 1
        elif t == "user":
            c = ev.get("message", {}).get("content")
            if isinstance(c, list):
                for b in c:
                    if b.get("type") == "tool_result":
                        x = b.get("content")
                        n = len(x) if isinstance(x, str) else sum(len(y.get("text", "")) for y in x or [])
                        res[ids.get(b.get("tool_use_id"), "?")] += n
    return msgs, tools, res, reads

def cost(msgs):
    i = sum(v[0] for v in msgs.values()); o = sum(v[1] for v in msgs.values())
    r = sum(v[2] for v in msgs.values()); w = sum(v[3] for v in msgs.values())
    return dict(turns=len(msgs), i=i, o=o, r=r, w=w, cost=i*W["i"]+o*W["o"]+r*W["r"]+w*W["w"])

def main():
    argv = sys.argv[1:]; verbose = "-v" in argv; vt = None
    if verbose:
        i = argv.index("-v"); vt = argv[i + 1]; del argv[i:i + 2]
    a = argv
    proj = a[0] if a else "lumb"; n = int(a[1]) if len(a) > 1 else 25
    runs = []
    for d in glob.glob(os.path.join(RUNS, proj + "-*")):
        if not os.path.exists(os.path.join(d, "trace.jsonl")): continue
        m = meta(d); runs.append((int(m.get("started", 0)), m, d))
    runs.sort(key=lambda x: x[0])
    byt = collections.OrderedDict()
    for s, m, d in runs: byt.setdefault(m["ticket"], []).append((m["role"], d))
    byt = collections.OrderedDict(sorted(byt.items(), key=lambda kv: max(int(os.path.basename(d).rsplit("-", 1)[1]) for _, d in kv[1])))
    sel = [vt] if verbose else list(byt)[-n:]
    tot = collections.defaultdict(lambda: collections.Counter())
    rows = []
    toolres = collections.Counter(); toolcalls = collections.Counter(); reads = collections.Counter()
    for t in sel:
        row = collections.Counter(); nruns = collections.Counter()
        for role, d in byt.get(t, []):
            msgs, tools, res, rd = parse(os.path.join(d, "trace.jsonl"))
            c = cost(msgs)
            row[role] += c["cost"]; nruns[role] += 1
            tot[role]["cost"] += c["cost"]; tot[role]["runs"] += 1; tot[role]["turns"] += c["turns"]
            for k in "iorw": tot[role][k] += c[k]
            toolres.update(res); toolcalls.update(tools)
            for f, k in rd.items():
                if k > 1: reads[os.path.basename(f)] += k - 1
            if verbose:
                print(f"{os.path.basename(d)} turns={c['turns']} out={c['o']} cache_r={c['r']} cache_w={c['w']} cost={c['cost']:.0f}")
        rows.append((t, row, nruns))
    print(f"{'ticket':8}{'total':>10}  " + "  ".join(f"{r}(runs)" for r in ("planner", "worker", "reviewer", "overseer")))
    for t, row, nr in rows:
        print(f"{t:8}{sum(row.values()):10.0f}  " + "  ".join(f"{row[r]:8.0f}({nr[r]})" for r in ("planner", "worker", "reviewer", "overseer")))
    print("\nBy role (weighted units):")
    g = sum(v["cost"] for v in tot.values()) or 1
    for r, v in sorted(tot.items(), key=lambda x: -x[1]["cost"]):
        print(f"  {r:9} {v['cost']:10.0f} {100*v['cost']/g:4.0f}%  runs={v['runs']} turns={v['turns']} avg_turns/run={v['turns']/v['runs']:.0f}  out={v['o']} cache_r={v['r']} cache_w={v['w']}")
    print("\nTool result chars (cost driver: re-read every later turn):")
    for k, v in toolres.most_common(8): print(f"  {k:10} {v:>10} chars  {toolcalls[k]} calls")
    print("\nRepeat Reads (extra reads of same file):")
    for k, v in reads.most_common(8): print(f"  {k:30} +{v}")

def ledger(proj):
    import datetime
    role = collections.Counter(); day = collections.Counter(); runs = collections.Counter()
    for l in open(os.path.expanduser("~/ov-workspace/.cache/usage.tsv"), encoding="utf8"):
        f = l.rstrip(chr(10)).split(chr(9))
        if len(f) < 9 or f[1] != proj: continue
        role[f[2]] += float(f[8]); runs[f[2]] += 1
        day[datetime.date.fromtimestamp(int(f[0])).isoformat()] += float(f[8])
    print(chr(10)+"Real $ by role (usage.tsv): " + ", ".join(f"{r} ${v:.0f} ({runs[r]} runs)" for r, v in role.most_common()))
    print("Last days: " + ", ".join(f"{d[5:]} ${day[d]:.0f}" for d in sorted(day)[-10:]))

main()
ledger(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else "lumb")
