"""Validate a Simplify run and render a chat summary, detailed report and optional proposals."""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile


STATUS = {
    "achieved": "🟢 Achieved", "improving": "🔵 Improving", "open": "🟡 Open",
    "constrained": "🟠 Constrained", "practical limit": "🟣 Practical limit",
    "unverified": "⚪ Unverified", "regressed": "🔴 Regressed",
}
CEILINGS = {"standard": 1, "deep": 3, "autonomous": 6}
OUTCOMES = {"achieved", "optimized", "improving", "approval needed", "research exhausted", "blocked"}
DELIVERY = {
    "paused": "🟠 Paused · work remains",
    "assessment": "Assessment only", "no-change": "No changes", "pending": "Pending",
    "held": "🔴 Held", "local": "Local only", "pushed": "Pushed",
    "deployed": "🟢 Deployed and verified", "rolled-back": "🔴 Rolled back",
}
AREAS = ("Architecture", "Maintainability", "Duplication", "Development",
         "Operations", "Technical debt", "Performance", "Reliability")
HEALTH = {"healthy": "🟢 Good", "watch": "🟡 Watch", "risk": "🔴 Risk", "unknown": "⚪ Unknown"}
TREND = {"better": "↑ Better", "steady": "→ Steady", "worse": "↓ Worse",
         "new": "First look", "unknown": "No comparison"}
PLAN = {
    "opportunity": "Opportunity", "recommendation": "Recommendation",
    "evidence": "Current constraint and evidence",
    "design": "Proposed change and alternative", "benefit": "Projected impact and confidence",
    "risk": "Risks, effort and dependencies", "phases": "Stages and compatibility",
    "proof": "Experiment and acceptance criteria", "rollback": "Stop and recovery plan",
    "research": "Local research", "boundary": "Limit of current authority",
    "approval": "Separate approval needed",
}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate field {key}")
        result[key] = value
    return result


def fields(item, names, path):
    if not isinstance(item, dict):
        raise ValueError(f"{path} must be an object")
    missing = set(names) - item.keys()
    extra = item.keys() - set(names)
    if missing or extra:
        raise ValueError(f"{path}: missing {sorted(missing)}, unexpected {sorted(extra)}")


def line(value, path):
    if not isinstance(value, str) or value.strip().lower() in {
        "", "-", "—", "tbd", "todo", "...", "…", "n/a", "placeholder",
    }:
        raise ValueError(f"{path} needs a value or an explanation")
    return " ".join(value.splitlines()).strip()


def rows(data, key, names, optional=False):
    items = data[key]
    if not isinstance(items, list) or (not items and not optional):
        raise ValueError(f"{key} needs {'an array' if optional else 'at least one row'}")
    result = []
    for i, item in enumerate(items):
        path = f"{key}[{i}]"
        fields(item, names, path)
        result.append({name: line(item[name], f"{path}.{name}") for name in names})
    return result


def table(headers, records):
    def row(cells):
        return "| " + " | ".join(cell.replace("|", "&#124;") for cell in cells) + " |"
    return "\n".join([row(headers), row(["---"] * len(headers)), *map(row, records)])


def health_table(health, detailed=False):
    headers = ["Area", "Health", "Since last run", "Why"]
    if detailed:
        headers.append("Effect")
    records = []
    for item in health:
        rating, trend = item["rating"], item["trend"]
        if rating not in HEALTH or trend not in TREND:
            raise ValueError(f"unknown health rating or trend for {item['area']}")
        if rating == "unknown" and trend not in ("new", "unknown"):
            raise ValueError("unknown health cannot establish a trend")
        record = [item["area"], HEALTH[rating], TREND[trend], item["finding"]]
        if detailed:
            record.append(item["consequence"])
        records.append(record)
    return table(headers, records)


def chat_report(info, brief, health, highlights, headline, plans, with_links):
    parts = [headline, info["summary"], brief["progress"],
             table(["What we measured", "Result", "Goal", "Status"], highlights),
             f"**Decision** — {info['decision']}"]
    links = ["[Full report](final-report.md)"]
    if plans:
        top = plans[0]
        decision = "Local research remains open." if top.get("research") == "open" else top["approval"]
        parts.append(f"**Recommendation** — {top['recommendation']} {decision}")
        links.append("[Proposal details](modernization.md)")
    parts.extend([brief["proof"], "### Codebase health", health_table(health)])
    if with_links:
        parts.append(" · ".join(links))
    return "\n\n".join(parts) + "\n"


def activity_summary(activity, delivery):
    fields(activity, ("checkpoints", "experiments"), "activity")
    totals, evidence = [], []
    for key, label in (("checkpoints", "verified checkpoint"),
                       ("experiments", "architectural experiment")):
        if not isinstance(activity[key], list):
            raise ValueError(f"activity.{key} needs a list of evidence references")
        refs = [line(value, f"activity.{key}") for value in activity[key]]
        if len(set(refs)) != len(refs):
            raise ValueError(f"duplicate activity.{key} evidence")
        if refs and delivery == "assessment" and key == "checkpoints":
            raise ValueError("assessment cannot claim implementation checkpoints")
        totals.append(f"{len(refs)} {label}{'' if len(refs) == 1 else 's'}")
        evidence.extend([label.capitalize(), ref] for ref in refs)
    return totals, evidence


def round_history(data, delivery, legacy):
    effort = line(data["effort"], "effort")
    if effort not in CEILINGS:
        raise ValueError("unknown effort")
    limit = data["ceiling"]
    if limit == "default":
        limit = CEILINGS[effort]
    if type(limit) is not int or limit < 1:
        raise ValueError("ceiling must be default or a positive integer")
    rounds = rows(data, "rounds", ("focus", "evidence", "search", "next"))
    if len(rounds) > limit:
        raise ValueError("rounds exceed the recorded ceiling")
    count = f"{len(rounds)} of {limit} rounds used"
    detail = [f"### {effort.capitalize()} · {count}",
              table(["Focus", "Evidence", "Fresh search", "Next decision"],
                    (r.values() for r in rounds))]
    if legacy:
        return "", detail
    totals, evidence = activity_summary(data["activity"], delivery)
    if evidence:
        detail.append(table(["Activity", "Evidence"], evidence))
    mode = "assessment" if delivery == "assessment" else "execution"
    summary = " · ".join([f"**{effort.capitalize()} {mode}**", count, *totals])
    return summary, detail


def render(data, with_links=True, check_archive=False):
    text = ("summary since conditions verdict coverage challenge decision reopen "
            "verification delivery release links").split()
    # Check the previous format in place without inventing historical counts.
    legacy = check_archive and isinstance(data, dict) and "activity" not in data
    keys = text + ["brief", "history", "goals", "health", "investigations",
                   "modernization", "effort", "ceiling", "rounds"]
    fields(data, keys if legacy else keys + ["activity"], "report")
    info = {name: line(data[name], name) for name in text}
    brief_keys = ("scope", "progress", "proof")
    fields(data["brief"], brief_keys, "brief")
    brief = {k: line(data["brief"][k], f"brief.{k}") for k in brief_keys}
    if brief["scope"] not in ("broad", "focused"):
        raise ValueError("brief.scope must be broad or focused")
    history = rows(data, "history", "measure original prior entry final impact".split())
    goals = rows(data, "goals", "kind name result target gap status display".split())
    health = rows(data, "health", "area rating trend finding consequence".split())
    areas = [item["area"] for item in health]
    if len(areas) != len(set(areas)):
        raise ValueError("duplicate health area")
    if brief["scope"] == "broad" and set(areas) != set(AREAS):
        raise ValueError(f"broad health needs exactly {', '.join(AREAS)}")
    trials = rows(data, "investigations", "question evidence decision outcome".split())
    outcomes = {t["outcome"] for t in trials}
    if outcomes - OUTCOMES:
        raise ValueError("unknown investigation outcome")
    plan_fields = {k: v for k, v in PLAN.items() if not legacy or k not in ("research", "boundary")}
    plans = rows(data, "modernization", plan_fields, optional=True)
    delivery = info["delivery"]
    if delivery not in DELIVERY or info["verdict"] not in ("stop", "continue", "pending"):
        raise ValueError("unknown delivery or review verdict")
    complete = delivery in ("local", "no-change", "pushed", "deployed")
    activity, rounds = round_history(data, delivery, legacy)
    research = {p["research"] for p in plans if not legacy}
    if research - {"open", "complete", "blocked"}:
        raise ValueError("unknown local research status")
    if "open" in research and complete:
        raise ValueError("unfinished local research: run the test or report a pause or hold")
    if "improving" in outcomes and complete:
        raise ValueError("unfinished investigation: continue work or report a pause or hold")
    groups = {"required": [], "stretch": []}
    highlights = []
    blocked = False
    seen = set()
    for i, goal in enumerate(goals):
        kind, status = goal["kind"], goal["status"]
        if kind not in groups or status not in STATUS:
            raise ValueError(f"goals[{i}]: unknown kind or status")
        identity = (kind, goal["name"], goal["target"])
        if identity in seen:
            raise ValueError(f"goals[{i}]: duplicate goal, distinguish workloads")
        seen.add(identity)
        required_miss = kind == "required" and status != "achieved"
        blocker = required_miss or status == "regressed"
        blocked = blocked or blocker
        label = "🔴 " + status.capitalize() if blocker else STATUS[status]
        if goal["display"] not in ("chat", "detail"):
            raise ValueError(f"goals[{i}]: display must be chat or detail")
        if goal["display"] == "chat" or blocker:
            target = f"{kind.capitalize()} {goal['target']}"
            highlights.append([goal["name"], goal["result"], target, label])
        groups[kind].append([goal["name"], goal["result"], goal["target"], goal["gap"], label])

    if complete and (blocked or info["verdict"] != "stop"):
        raise ValueError("completion conflicts with unresolved checks or depth review")
    if not highlights:
        raise ValueError("choose at least one goal to display in chat")
    labels = [DELIVERY[delivery]]
    if blocked and delivery not in ("held", "rolled-back"):
        labels.append("🔴 Unresolved checks")
    if not blocked and groups["required"]:
        labels.append("🟢 Required goals met")
    if not blocked and any(g["kind"] == "stretch" and g["status"] != "achieved" for g in goals):
        labels.append("🟡 Stretch goals open")
    headline = "**" + " · ".join(labels) + "**"
    same_start = all(h["prior"] == h["entry"] for h in history)
    baseline = ["Prior / entry", "Final"] if same_start else ["Prior", "Entry → final"]
    parts = [
        headline, info["summary"], brief["progress"],
        f"**Since last run** — {info['since']}", "### Changes and progress",
        table(["Measure", "Original", *baseline, "Impact"],
              ([h["measure"], h["original"], h["prior"],
                h["final"] if same_start else f"{h['entry']} → {h['final']}", h["impact"]]
               for h in history)),
    ]
    for kind, records in groups.items():
        if records:
            parts.extend([f"### {kind.capitalize()} goals",
                          table(["Workflow", "Result", "Target", "Margin or gap", "Status"], records)])
    parts.extend([
        info["conditions"], "### Codebase health",
        health_table(health, detailed=True),
        *rounds, "### Experiments and discoveries",
        table(["Investigation", "Evidence", "Decision", "Outcome"], (t.values() for t in trials)),
    ])
    files = {}
    if plans:
        title = "### Modernization · separate approval needed" if legacy else "### Modernization proposals"
        parts.extend([title,
                      table(["Opportunity", "Projected impact", "Decision needed"],
                            ([p["opportunity"], p["benefit"], p["approval"]] for p in plans))])
        detail = ["# Modernization proposals", "Planning only. No rollout or migration is authorized."]
        for i, plan in enumerate(plans, 1):
            detail.append(f"## {i}. {plan['opportunity']}")
            for key, title in plan_fields.items():
                if key == "opportunity":
                    continue
                if key == "approval" and plan.get("research") == "open":
                    title = "Possible later decision"
                detail.append(f"**{title}** — {plan[key]}")
        files["modernization.md"] = "\n\n".join(detail) + "\n"
    parts.extend([
        "### Stopping decision",
        f"**Independent review · {info['verdict']}** — {info['coverage']}",
        f"**Case for continuing** — {info['challenge']}",
        f"**Decision** — {info['decision']} **Revisit** — {info['reopen']}",
        "### Verification and delivery", info["verification"], info["release"], info["links"],
    ])
    files["final-report.md"] = "\n\n".join(parts) + "\n"
    chat_headline = f"{headline}\n\n{activity}" if activity else headline
    files["chat.md"] = chat_report(info, brief, health, highlights, chat_headline, plans, with_links)
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="run's report.json or - for standard input")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="replace generated files beside report.json")
    mode.add_argument("--check", action="store_true", help="check saved files against report.json")
    args = parser.parse_args()
    path = Path(args.input)
    if args.input == "-" and (args.write or args.check):
        parser.error("file operations require report.json")
    try:
        raw = sys.stdin.read() if args.input == "-" else path.read_text(encoding="utf-8")
        files = render(json.loads(raw, object_pairs_hook=unique_object),
                       with_links=args.input != "-", check_archive=args.check)
        if args.write or args.check:
            if path.name != "report.json":
                parser.error("file operations require report.json")
            if "modernization.md" not in files and path.with_name("modernization.md").exists():
                raise ValueError("stale modernization.md, reconcile or archive the prior proposal")
            for name, contents in files.items():
                output = path.with_name(name)
                if args.check:
                    if output.read_bytes() != contents.encode("utf-8"):
                        raise ValueError(f"stale {name}, regenerate from report.json")
                else:
                    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
                        draft = Path(tmp) / name
                        draft.write_bytes(contents.encode("utf-8"))
                        os.replace(draft, output)
        if not args.check:
            sys.stdout.write(files["chat.md"])
            if args.input == "-":
                sys.stdout.write("\n" + files["final-report.md"])
                if "modernization.md" in files:
                    sys.stdout.write("\n" + files["modernization.md"])
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
