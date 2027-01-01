"""Validate a Streamline run and render a chat summary, detailed report and optional proposals."""
import argparse
from collections import Counter
from decimal import Decimal, localcontext
import json
import operator
import os
from pathlib import Path
import re
from statistics import median
import sys
import tempfile
from urllib.parse import quote, unquote


STATUS = {
    "achieved": "🟢 Achieved", "improving": "🔵 Improving", "open": "🟡 Open",
    "constrained": "🟠 Constrained", "practical limit": "🟣 Practical limit",
    "unverified": "⚪ Unverified", "regressed": "🔴 Regressed",
}
NEXT_STEPS = {
    "none": "🟢 No further action",
    "rerun": "🔵 Run Streamline again",
    "targeted": "🟣 Pursue targeted optimization",
    "design": "🟣 Run Streamline in architecture mode",
    "architecture": "🟡 Consider architectural modernization",
    "blocker": "🔴 Resolve a blocker first",
}
NEXT_HEADING = "### What I’d do next"
OPENING = "**This run** — "
INVESTIGATION = "**Further investigation** — "
ARCHITECTURE = "**Architecture** — "
COMPARISON = "**Estimate check** — "
FORECAST = "**Forecast check** — "
TIMING_WARNING = "🟠 **Timing uncertainty**"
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


def rows(data, key, names, optional=False, *, extra_fields=None):
    items = data[key]
    if not isinstance(items, list) or (not items and not optional):
        raise ValueError(f"{key} needs {'an array' if optional else 'at least one row'}")
    result = []
    for i, item in enumerate(items):
        path = f"{key}[{i}]"
        keys = names
        if extra_fields and isinstance(item, dict):
            for field, values, *extra in (extra_fields if isinstance(extra_fields, list) else [extra_fields]):
                if item.get(field) in values:
                    keys = [*keys, *extra]
        fields(item, keys, path)
        result.append({name: line(item[name], f"{path}.{name}") for name in keys})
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
        reason = item["finding"]
        if "previous" in item:
            if item["previous"] == reason:
                raise ValueError("a change in health needs distinct previous and current evidence")
            if detailed:
                reason = f"{item['previous']} → {reason}"
        record = [item["area"], HEALTH[rating], TREND[trend], reason]
        if detailed:
            record.append(item["consequence"])
        records.append(record)
    return table(headers, records)


def adverse_signal(goal):
    return goal.get("observed") == "worse" or goal.get("change") in ("possible regression", "regressed")


def goal_label(goal, version):
    """Keep compliance distinct from the change since entry."""
    entry, change, status = goal["entry"], goal["change"], goal["status"]
    if entry not in ("met", "missed", "unknown"):
        raise ValueError("goal entry must be met, missed or unknown")
    if change not in ("improved", "unchanged", "unknown", "possible regression", "regressed"):
        raise ValueError("unknown goal change")
    if entry == "unknown" and change != "unknown":
        raise ValueError("a change needs comparable entry evidence")
    if goal["before"] == goal["result"] and change in ("improved", "regressed"):
        raise ValueError("show distinct measurements for a verified change")
    if status == "improving" and change != "improved":
        raise ValueError("improving needs a measured improvement")
    if status == "regressed" and change != "regressed":
        raise ValueError("regressed needs confirmed deterioration")
    met = status == "achieved"
    unmet = "unmet" if version >= 7 else "below target"
    if entry == "missed" and met and change != "improved":
        raise ValueError("a newly met goal needs a verified improvement")
    if entry == "met" and not met and status != "unverified" and not adverse_signal(goal):
        raise ValueError("investigate loss of a previously met goal")
    observed = goal.get("observed")
    if observed is not None:
        if observed not in ("better", "worse", "same", "unclear"):
            raise ValueError("unknown observed direction")
        if entry == "unknown" and observed != "unclear":
            raise ValueError("observed direction needs comparable entry evidence")
        expected = {"improved": "better", "regressed": "worse"}.get(change)
        if expected and observed != expected:
            raise ValueError("change conflicts with observed direction")
    if adverse_signal(goal):
        warning = "🔴 Regressed" if change == "regressed" else "🟠 Possible regression"
        result = "met" if met else "unverified" if status == "unverified" else unmet
        if version >= 6 and status in ("constrained", "practical limit"):
            result = status
        if observed == "worse" and change in ("unknown", "unchanged"):
            return f"🟠 {result.capitalize()} · worse sample, inconclusive"
        return f"{warning} · {result}"
    if met:
        if entry == "missed":
            return "🟢 Met · improved" if goal["kind"] == "engineering" else "🟢 Newly achieved"
        if entry == "unknown":
            return "🟢 Met · no comparison"
        return "🟢 Maintained" + (" · improved" if change == "improved" else "")
    if status == "unverified":
        return STATUS[status]
    verdict = {"open": unmet, "improving": unmet,
               "constrained": "Constrained", "practical limit": "Practical limit"}[status]
    if change == "improved":
        return f"🔵 Improved · {verdict.lower()}"
    if change == "unchanged":
        return f"⚪ Unchanged · {verdict.lower()}"
    return f"🟡 {unmet.capitalize()}" if status == "open" else STATUS[status]


def next_step(item, delivery, blocked, plans, unfinished, version):
    """The overall recommendation is independent of proposal order."""
    if not isinstance(item, dict):
        raise ValueError("closing must be an object")
    kind = line(item.get("kind"), "closing.kind")
    if kind not in NEXT_STEPS or (kind == "design" and version < 13):
        raise ValueError("closing needs one known kind")
    if blocked and kind != "blocker":
        raise ValueError("closing must address the blocker first")
    if kind == "none" and (unfinished or delivery in ("paused", "pending")):
        raise ValueError("closing cannot dismiss unfinished work")
    if kind == "architecture" and not plans:
        raise ValueError("architectural advice needs a modernization proposal")
    keys = ["kind", "reason"]
    if kind != "none":
        external = kind in ("architecture", "blocker") and "prerequisite" in item
        keys.append("prerequisite" if external else "prompt")
    fields(item, keys, "closing")
    reason = line(item["reason"], "closing.reason")
    label = "🟣 Focused investigation warranted" if version >= 8 and kind == "targeted" else NEXT_STEPS[kind]
    parts = [NEXT_HEADING, f"**{label}** — {reason}"]
    if "prompt" in item:
        prompt = line(item["prompt"], "closing.prompt")
        if kind == "design":
            if re.search(r"\$streamline\b|\bfull[- ](?:stop|send)\b|--architecture\b", prompt, re.I):
                raise ValueError("write the design question only, the report supplies the command")
            prompt = f"$streamline --architecture {prompt}"
        parts.append(f"> {prompt}")
    if "prerequisite" in item:
        parts.append(f"**Needed first** — {line(item['prerequisite'], 'closing.prerequisite')}")
    return "\n\n".join(parts)


def decision_thresholds(data, closing, reopen):
    """Check common numeric triggers. Reviewers also check thresholds expressed in prose."""
    items = rows(data, "thresholds", ["condition", "basis", "decision"], optional=True)
    advice = [line(value, key) for key, value in data["closing"].items() if key != "kind"]
    advice.append(reopen)
    advice.extend(line(t["reopen"], "reopen") for t in data["investigations"] if "reopen" in t)
    seen = set()
    for item in items:
        condition = item["condition"]
        if condition in seen or not any(condition in text for text in advice):
            raise ValueError("use each threshold condition once and quote it from the advice or reopening rule")
        seen.add(condition)
    comparison = re.compile(
        r"(?:[<>]=?|[≤≥]|\b(?:under|over|below|above|exceeds?|reach(?:es)?|at least|at most|"
        r"more than|less than|fewer than|greater than)\s+)\s*[$€£]?\d+(?:[.,]\d+)*", re.I)
    for text in advice:
        spans = [span for condition in seen for span in re.finditer(re.escape(condition), text)]
        for match in comparison.finditer(text):
            if not any(span.start() <= match.start() and match.end() <= span.end() for span in spans):
                raise ValueError(f"explain the threshold in advice or reopening rule: {match[0]}")
    visible = [t["basis"] for t in items if t["condition"] in closing]
    if visible:
        closing += "\n\n**Why this threshold matters** — " + " ".join(visible)
    return closing, items


def decision_label(data, delivery):
    if data.get("version", 0) >= 15 and delivery == "assessment":
        return "Assessment decision"
    if data.get("version", 0) < 6 or delivery == "pending":
        return "Decision"
    count = len(data["rounds"])
    verb = "paused" if delivery == "paused" else "stopped"
    return f"Why I {verb} after {count} round{'' if count == 1 else 's'}"


def chat_report(info, brief, health, highlights, headline, activity, plans, with_links, takeaways, notes,
                decision, closing, *, assessment, visual):
    parts = [headline]
    if "impact" in brief:
        parts.extend([info["summary"], brief["progress"], activity])
    else:
        if activity:
            parts.append(activity)
        parts.extend([info["summary"], brief["progress"]])
    if takeaways:
        parts.append("\n".join(f"- **Round {i}** — {note}" for i, note in enumerate(takeaways, 1)))
    parts.extend(notes)
    result = "Before → now" if takeaways else "Result"
    columns = (["Capability", "Current state", "Recommended direction", "Status"] if assessment
               else ["What we measured", result, "Goal", "Status"])
    parts.append(table(columns, highlights))
    if "timing" in brief:
        parts.append(f"{TIMING_WARNING} — † Slower sample, inconclusive. {brief['timing']}")
    parts.append(decision)
    links = ["[Full report](final-report.md)"]
    if visual:
        links.insert(0, "[Visual executive report](executive.html)")
    if plans:
        if not closing:  # Preserve archived reports.
            top = plans[0]
            parts.append(f"**Recommendation** — {top['recommendation']} {proposal_decision(top)}")
        links.append("[Proposal details](modernization.md)")
    if takeaways:
        parts.extend(["### Codebase health", health_table(health)])
        if "validation" in brief:
            parts.append(f"**Verification** — {brief['validation']} {brief['review']}")
        parts.append(brief["proof"])
    else:
        parts.extend([brief["proof"], "### Codebase health", health_table(health)])
    if closing:
        parts.append(closing)
    if with_links:
        parts.append(" · ".join(links))
    return "\n\n".join(parts) + "\n"


def references(activity, key):
    if not isinstance(activity[key], list):
        raise ValueError(f"activity.{key} needs a list")
    refs = [line(value, f"activity.{key}") for value in activity[key]]
    if len(set(refs)) != len(refs):
        raise ValueError(f"duplicate activity.{key} evidence")
    return refs


def activity_summary(activity, delivery, version):
    current = version >= 3
    names = ["checkpoints", "experiments"]
    if version >= 9:
        names.append("architecture")
    fields(activity, [*names, "maintenance"] if current else names, "activity")
    checkpoints = references(activity, "checkpoints")
    if checkpoints and delivery == "assessment":
        raise ValueError("assessment cannot claim implementation checkpoints")
    evidence = [["Verified checkpoint", ref] for ref in checkpoints]
    notes = []
    if current:
        experiments = rows(activity, "experiments", ["design", "result", "disposition", "evidence"],
                           optional=True)
        if len({e["design"] for e in experiments}) != len(experiments):
            raise ValueError("duplicate experiment design")
        for e in experiments:
            disposition = e["disposition"]
            if disposition not in ("retained", "prototype", "discarded"):
                raise ValueError("unknown experiment disposition")
            if disposition == "retained" and delivery in ("assessment", "no-change"):
                raise ValueError("no implementation can be retained in this mode")
            if disposition == "retained" and version >= 9 and (not checkpoints or delivery == "rolled-back"):
                raise ValueError("retained experiment needs a verified checkpoint still in effect")
            if disposition != "retained" and not notes:
                title = "Prototype only" if disposition == "prototype" else "Discarded experiment"
                notes.append(f"**{title} · {e['design']}** — {e['result']}")
            evidence.append([f"Experiment · {disposition}",
                             f"{e['design']} — {e['result']} ({e['evidence']})"])
        upkeep = references(activity, "maintenance")
        if upkeep:
            notes.append("**Maintenance** — " + " ".join(upkeep))
            evidence.extend(["Maintenance", item] for item in upkeep)
    else:
        experiments = references(activity, "experiments")
        evidence.extend(["Architectural experiment", ref] for ref in experiments)
    totals = [f"{len(items)} {label}{'' if len(items) == 1 else 's'}"
              for items, label in ((checkpoints, "verified checkpoint"),
                                   (experiments, "architectural experiment"))
              if version < 15 or delivery != "assessment" or items]
    if version >= 9:
        changes = rows(activity, "architecture", ["change", "effect", "evidence"], optional=True)
        if changes and delivery in ("assessment", "no-change", "rolled-back"):
            raise ValueError("cannot claim retained architecture in this mode")
        if changes and not checkpoints:
            raise ValueError("retained architecture needs a verified checkpoint")
        if len({c["change"] for c in changes}) != len(changes):
            raise ValueError("duplicate architecture change")
        if changes:
            totals.append(f"{len(changes)} architectural change{'' if len(changes) == 1 else 's'}")
            notes.insert(0, f"{ARCHITECTURE}{changes[0]['change']} {changes[0]['effect']}")
            evidence.extend(["Architecture", f"{c['change']} {c['effect']} ({c['evidence']})"]
                            for c in changes)
    return totals, evidence, notes


def round_history(data, delivery):
    effort = line(data["effort"], "effort")
    if effort not in CEILINGS:
        raise ValueError("unknown effort")
    limit = data["ceiling"]
    if limit == "default":
        limit = CEILINGS[effort]
    if type(limit) is not int or limit < 1:
        raise ValueError("ceiling must be default or a positive integer")
    keys = ["focus", "evidence", "search", "next"]
    archived = "version" not in data
    rounds = rows(data, "rounds", keys if archived else [*keys, "takeaway"])
    takeaways = [] if archived else [r.pop("takeaway") for r in rounds]
    if len(rounds) > limit:
        raise ValueError("rounds exceed the recorded ceiling")
    count = f"{len(rounds)} of {limit} rounds used"
    detail = [f"### {effort.capitalize()} · {count}",
              table(["Focus", "Evidence", "Fresh search", "Next decision"],
                    (r.values() for r in rounds))]
    if "activity" not in data:
        return "", detail, takeaways, []
    totals, evidence, notes = activity_summary(data["activity"], delivery, data.get("version", 0))
    if evidence:
        detail.append(table(["Activity", "Evidence"], evidence))
    mode = "assessment" if delivery == "assessment" else "execution"
    summary = " · ".join([f"**{effort.capitalize()} {mode}**", count, *totals])
    return summary, detail, takeaways, notes


def proposal_decision(plan):
    if plan.get("research") == "open":
        return "Local research remains open."
    if "checks" in plan and plan["research"] == "blocked":
        return "Local testing is blocked."
    return plan["approval"]


def audited_checks(item, checks, path):
    criteria = rows(item, "criteria", ["test", "source"])
    sources = {c["test"]: c["source"] for c in criteria}
    if len(sources) != len(criteria):
        raise ValueError(f"{path}: duplicate audit criterion")
    states = {c["test"]: c["state"] for c in checks}
    missing, extra = sources.keys() - states.keys(), states.keys() - sources.keys()
    if missing or extra:
        raise ValueError(f"{path}: missing checks {sorted(missing)}, unaudited tests {sorted(extra)}")
    records = []
    for check in checks:
        test, evidence = check["test"], check["evidence"]
        if check["state"] == "incompatible":
            remedy = check["alternative"]
            if states.get(remedy) in (None, "incompatible", "restricted"):
                raise ValueError(f"{path}: {test} needs a distinct local alternative check")
            evidence += f" See alternative — {remedy}."
        records.append([test, sources[test], check["state"], evidence])
    return table(["Test", "Source", "State", "Evidence"], records)


def proposal_rows(data, plan_fields, current):
    if not current:
        return rows(data, "modernization", plan_fields, optional=True)
    audited = data["version"] >= 4
    items = data["modernization"]
    if not isinstance(items, list):
        raise ValueError("modernization needs an array")
    plans = []
    for i, item in enumerate(items):
        path = f"modernization[{i}]"
        keys = [k for k in plan_fields if k != "research"]
        fields(item, [*keys, "checks", "criteria"] if audited else [*keys, "checks"], path)
        plan = {k: line(item[k], f"{path}.{k}") for k in keys}
        checks = rows(item, "checks", ["test", "state", "evidence"],
                      extra_fields=("state", ("incompatible",), "alternative") if audited else None)
        states = {check["state"] for check in checks}
        allowed = {"passed", "failed", "settled", "available", "blocked", "restricted"}
        if audited:
            allowed.add("incompatible")
        if states - allowed:
            raise ValueError(f"{path}: unknown research check state")
        if states == {"restricted"}:
            raise ValueError(f"{path}: account for local feasibility before deferring rollout")
        if len({check["test"] for check in checks}) != len(checks):
            raise ValueError(f"{path}: duplicate research test")
        plan["research"] = "blocked" if "blocked" in states else "complete"
        if "available" in states:
            plan["research"] = "open"
        if audited:
            plan["checks"] = audited_checks(item, checks, path)
        else:
            plan["checks"] = table(["Test", "State", "Evidence"], (c.values() for c in checks))
        plans.append(plan)
    return plans


def investigation_rows(data, archived, audited):
    trial_keys = "question evidence decision outcome".split()
    extra = [("outcome", ("research exhausted",), "diagnostic")] if audited else []
    version = data.get("version", 0)
    if version >= 12:
        trial_keys.insert(0, "workflow")
        extra.append(("outcome", ("rejected",), "counterexample", "remaining"))
    if version >= 9:
        bounds = ("constraint", "challenge", "finding") if version >= 12 else ()
        extra.append(("outcome", ("optimized",), "proof", "alternative", "residual", "reopen", *bounds))
    trials = rows(data, "investigations", trial_keys if archived else [*trial_keys, "next"],
                  extra_fields=extra)
    outcomes = {t["outcome"] for t in trials}
    allowed = OUTCOMES | {"rejected"} if version >= 12 else OUTCOMES
    if outcomes - allowed:
        raise ValueError("unknown investigation outcome")
    if version >= 12 and len({t["question"].casefold() for t in trials}) != len(trials):
        raise ValueError("duplicate investigation question: consolidate evidence for the same opportunity")
    if not archived:
        steps = {"available": "Run next test", "limit": "Limit reached", "settled": "No further test",
                 "blocked": "Dependency missing", "permission": "Needs approval"}
        for trial in trials:
            step = trial["next"]
            if audited:
                outcome = trial["outcome"]
                if outcome == "rejected":
                    trial["decision"] += (f" Counterexample — {trial.pop('counterexample')} "
                                          f"Remaining options — {trial.pop('remaining')}")
                if outcome == "optimized" and data["version"] >= 9:
                    proof = trial.pop("proof")
                    residual = trial.pop("residual")
                    if proof not in ("measurement", "bound", "tradeoff") or step != "settled":
                        raise ValueError("optimized needs a settled measurement, bound or tradeoff")
                    if proof != "tradeoff" and not re.match(
                            r"^[<≤≈~]?\s*\d+(?:[.,]\d+)*\s*(?:%|[^\W\d_])", residual):
                        raise ValueError("quantify the remaining gain first with a number and unit")
                    if version >= 12:
                        constraint = trial.pop("constraint")
                        challenge = trial.pop("challenge")
                        finding = trial.pop("finding")
                        distinct = (constraint, trial["alternative"], trial["evidence"], challenge, finding)
                        if len({x.casefold() for x in distinct}) != len(distinct):
                            raise ValueError("distinguish the workflow constraint, designs and evidence")
                        trial["decision"] += (f" Constraint — {constraint} "
                                              f"Independent challenge — {challenge} {finding}")
                    trial["decision"] = (f"{trial['decision']} {proof.capitalize()} — "
                                         f"{trial.pop('alternative')} {residual} "
                                         f"Reopen — {trial.pop('reopen')}")
                if outcome == "research exhausted":
                    reasons = {"answered": "Already answered", "immaterial": "No material effect",
                               "retries exhausted": "Retry budget spent"}
                    if step not in reasons:
                        raise ValueError("unfinished investigation: justify the exhausted diagnostic")
                    trial["decision"] = f"{trial.pop('diagnostic')} — {trial['decision']}"
                    trial["next"] = reasons[step]
                    continue
                required = {"permission": "approval needed", "blocked": "blocked"}
                if (step in required or outcome in required.values()) and required.get(step) != outcome:
                    raise ValueError("unfinished investigation: match the constraint to the outcome")
            if step not in steps:
                raise ValueError("unknown investigation next step")
            if step in ("available", "limit") and trial["outcome"] != "improving":
                raise ValueError("unfinished investigation: retain the actionable next step")
            if trial["outcome"] == "improving":
                if step == "settled":
                    raise ValueError("unfinished investigation cannot be settled")
                trial["outcome"] = "Test pending"
            trial["next"] = steps[step]
    return trials, outcomes


def investigation_summary(data):
    """Count unique decisions, independently of rounds, checkpoints or trials."""
    categories = {"achieved": "implemented", "rejected": "rejected",
                  "approval needed": "deferred", "blocked": "deferred",
                  "improving": "pending", "optimized": "at a practical limit",
                  "research exhausted": "closed after research"}
    counts = Counter(categories[t["outcome"].strip()] for t in data["investigations"])
    if counts["implemented"] and (data["delivery"] in ("assessment", "no-change", "rolled-back")
                                  or not data["activity"]["checkpoints"]):
        raise ValueError("implemented opportunities need a retained verified checkpoint")
    total = sum(counts.values())
    noun = "opportunity" if total == 1 else "opportunities"
    parts = [f"**Investigations** — {total} {noun}"]
    parts.extend(f"{counts[k]} {k}" for k in dict.fromkeys(categories.values()) if counts[k])
    return " · ".join(parts)


def secondary_results(data, history):
    selection = data["secondary"]
    fields(selection, ["measures", "reason"], "secondary")
    reason = line(selection["reason"], "secondary.reason")
    names = references(selection, "measures")
    if len(names) > 2:
        raise ValueError("select at most two secondary results")
    results = []
    for name in names:
        matches = [row for row in history if row["measure"] == name]
        if len(matches) != 1 or matches[0]["entry"] == matches[0]["final"]:
            raise ValueError(f"{name}: select one changed entry-to-final history row")
        row = matches[0]
        results.append(f"{name} {row['entry']} → {row['final']} ({row['impact']})")
    return ("**Other results** — " + " · ".join(results) if results else ""), reason


def recovery_details(items, delivery, failed):
    """Keep qualification evidence and causal investigation separate."""
    if not isinstance(items, list):
        raise ValueError("recovery needs an array")
    if delivery == "assessment" and items:
        raise ValueError("assessment cannot claim release recovery")
    states = {}
    details = []
    for i, item in enumerate(items):
        path = f"recovery[{i}]"
        keys = ["gate", "failure", "probes", "finding", "state", "next"]
        repair = None
        if isinstance(item, dict) and "repair" in item:
            keys.append("repair")
            repair = line(item["repair"], f"{path}.repair")
        fields(item, keys, path)
        gate = line(item["gate"], f"{path}.gate")
        state = line(item["state"], f"{path}.state")
        if gate in states:
            raise ValueError(f"duplicate recovery gate: {gate}")
        states[gate] = state
        probes = rows(item, "probes", ["hypothesis", "test", "result"], optional=True)
        if len(probes) > 2 or any(len({" ".join(p[k].casefold().split()) for p in probes}) != len(probes)
                                  for k in ("hypothesis", "test")):
            raise ValueError(f"{path}: use at most two distinct diagnostic probes")
        if state == "exhausted" and not probes:
            raise ValueError("exhausted acceptance retries cannot replace diagnostic evidence")
        if state == "repairable":
            if repair:
                raise ValueError("capture repair already attempted")
            if delivery != "pending":
                raise ValueError("keep delivery pending while a capture repair is available")
        if state == "available" and (delivery != "pending" or len(probes) == 2):
            raise ValueError("continue available diagnosis within its budget or record the limit")
        if state == "limit" and delivery not in ("paused", "rolled-back"):
            raise ValueError("pause when a limit interrupts diagnosis")
        if state not in ("available", "repairable", "blocked", "permission", "limit", "exhausted", "resolved"):
            raise ValueError(f"{path}: unknown recovery state")
        if state != "resolved" and delivery not in ("pending", "held", "paused", "rolled-back"):
            raise ValueError(f"unresolved release blocker: {gate}")
        details.extend([f"#### {gate} · {state}", line(item["failure"], f"{path}.failure")])
        if probes:
            details.append(table(["Hypothesis", "Diagnostic", "Result"], (p.values() for p in probes)))
        if repair:
            details.append(f"**Diagnostic repair** — {repair}")
        details.extend([line(item["finding"], f"{path}.finding"), line(item["next"], f"{path}.next")])
    unresolved = {gate for gate, state in states.items() if state != "resolved"}
    if delivery in ("held", "rolled-back") and not unresolved:
        raise ValueError("a held or rolled-back release needs an unresolved recovery record")
    if delivery != "assessment" and failed - unresolved:
        raise ValueError(f"missing unresolved recovery for {sorted(failed - unresolved)}")
    return ["### Release recovery", *details] if details else []


def incident_notes(data):
    items = rows(data, "incidents", ["event", "impact", "state", "evidence"], optional=True)
    notes = []
    for item in items:
        if item["state"] not in ("recovered", "unresolved"):
            raise ValueError("incident state must be recovered or unresolved")
        label = "🟠 Recovered incident" if item["state"] == "recovered" else "🔴 Unresolved incident"
        notes.append(f"**{label}** — {item['event']} {item['impact']} {item['evidence']}")
    return notes, any(item["state"] == "unresolved" for item in items)


COMPARATORS = {"<": operator.lt, "≤": operator.le, "<=": operator.le,
               ">": operator.gt, "≥": operator.ge, ">=": operator.ge}
NUMBER = r"-?\d+(?:\.\d+)?"


def measured_goal(goal, index):
    """Compare decimal observations in the target unit, before formatting."""
    if not isinstance(goal, dict):
        return goal
    result = goal.get("result")
    target = re.fullmatch(rf"(<=|>=|[<>≤≥])\s*({NUMBER})\s*([^\d\s]*)", str(goal.get("target", "")).strip())
    path = f"goals[{index}].result"
    if not isinstance(result, dict):
        if goal.get("gap") == "auto":
            raise ValueError(f"{path}: automatic gap needs raw samples")
        if (re.match(r"\s*[<>≤≥]", str(goal.get("target", "")))
                and re.search(r"\b(median|p50|typical)\b", f"{result} {goal['target']}", re.I)
                and goal.get("status") != "unverified"):
            raise ValueError(f"{path}: supply the unrounded median samples")
        return goal
    fields(result, ["rule", "values", "context"], path)
    rule, values = result["rule"], result["values"]
    context = line(result["context"], path + ".context")
    if not target or rule not in ("median", "each"):
        raise ValueError(f"{path}: need a numeric comparison target and median or each rule")
    if not isinstance(values, list) or not values or not all(
            isinstance(v, str) and re.fullmatch(NUMBER, v) for v in values):
        raise ValueError(f"{path}: supply decimal strings in target units")
    op, threshold, unit = target.groups()
    limit = Decimal(threshold)
    numbers = [Decimal(v) for v in values]
    with localcontext() as ctx:
        ctx.prec = 2 * max(map(len, [threshold, *values])) + 2
        middle = median(numbers)
        worst = max(numbers) if op[0] in "<≤" else min(numbers)
        value = middle if rule == "median" else worst
        gap = abs(value - limit)
    compare = COMPARATORS[op]
    passed = compare(value, limit)
    count = sum(compare(n, limit) for n in numbers)
    status = goal.get("status")
    if status not in ("unverified", "regressed") and passed != (status == "achieved"):
        raise ValueError(f"{path}: status disagrees with unrounded {rule} rule")
    if goal.get("gap") != "auto":
        raise ValueError(f"{path}: use gap auto with raw samples")
    suffix = f" {unit}" if unit else ""
    statistic = "median" if rule == "median" else "worst"
    # Keep the summary compact unless rounding obscures the side of the boundary.
    shown = Decimal(f"{value:.5g}")
    if shown.compare(limit) != value.compare(limit):
        shown = value
    display = f"{shown:f}{suffix} {statistic}, {count}/{len(values)} passed, {context}"
    if rule == "median" and 0 < count < len(values):
        display += " · consistency unproven"
    shown_gap = Decimal(f"{gap:.5g}")
    distance = f"{shown_gap:f}{suffix} {'inside' if passed else 'outside'}"
    if gap == 0:
        distance = "At inclusive limit" if passed else "At boundary, strict limit missed"
    return dict(goal, result=display, gap=distance)


def workflow_coverage(data, goals):
    """Reconcile both directions, including benchmarks absent from the chosen priorities."""
    exclusions = ("retired", "immaterial", "check only", "outside scope")
    shared = ("objective", "reason") if data["version"] < 10 else (
        "objective", "bottleneck", "conditions", "decision")
    link = "alias" if data["version"] >= 11 else "shared"
    if data["version"] >= 11:
        shared += ("counterexample",)
    inventory = rows(data, "inventory", ["workflow", "source", "coverage"], extra_fields=[
        ("coverage", exclusions, "reason"), ("coverage", (link,), *shared)])
    objectives = {g["name"] for g in goals if g["kind"] == "engineering"}
    required = {g["name"] for g in goals if g["kind"] == "required"}
    aspirations = {g["name"] for g in goals if g["kind"] == "stretch"}
    seen = set()
    records = []
    for item in inventory:
        name, coverage = item["workflow"], item["coverage"]
        if name in seen:
            raise ValueError(f"{name}: duplicate inventory workflow")
        seen.add(name)
        if coverage not in (*exclusions, "objective", link):
            raise ValueError(f"{name}: unknown inventory coverage")
        if (coverage == "objective") != (name in objectives):
            raise ValueError(f"{name}: reconcile inventory with engineering objective")
        if coverage == "outside scope" and data["brief"]["scope"] == "broad":
            raise ValueError(f"{name}: broad inventory cannot exclude by scope")
        if coverage == "check only" and (name not in required or name in aspirations):
            raise ValueError(f"{name}: check only needs a standalone requirement")
        detail = item.get("reason", "")
        if coverage == link:
            if item["objective"] not in objectives:
                raise ValueError(f"{name}: name the canonical engineering objective")
            if data["version"] >= 10:
                proof = [item[k] for k in shared[1:]]
                if len({part.casefold() for part in proof}) != len(proof):
                    raise ValueError(f"{name}: distinguish the evidence for each field")
                detail = " ".join(proof[:3])
            if data["version"] >= 11:
                if name in required or name in aspirations:
                    raise ValueError(f"{name}: a distinct goal needs its own objective")
                detail += f" Divergence check — {item['counterexample']}"
            detail = f"{item['objective']} — {detail}"
        records.append([name, item["source"], coverage, detail])
    missing = {g["name"] for g in goals} - seen
    if missing:
        raise ValueError(f"missing inventory workflows: {', '.join(sorted(missing))}")
    return table(["Workflow", "Source", "Coverage", "Reason or shared objective"], records)


def forecast_evidence(data, objectives, detail, notes):
    """Compare prior predictions without turning them into release criteria."""
    forecasts = rows(data, "forecasts", "workflow prediction outcome evidence adjustment".split(),
                     optional=True)
    workflows = {g["name"] for g in objectives}
    missing = {g["name"] for g in objectives if g["method"] == "estimate"}
    seen = set()
    for f in forecasts:
        name, prediction, outcome = f["workflow"], f["prediction"], f["outcome"]
        if name not in workflows:
            raise ValueError("link each forecast to an engineering objective by workflow")
        if (name, prediction) in seen:
            raise ValueError(f"{name}: duplicate forecast")
        seen.add((name, prediction))
        missing.discard(name)
        if outcome not in ("within", "better", "worse", "pending", "inconclusive"):
            raise ValueError(f"{name}: unknown forecast outcome")
        if not re.search(r"\d", prediction):
            raise ValueError(f"{name}: include the numerical prediction")
        if outcome in ("within", "better", "worse") and not re.search(r"\d", f["evidence"]):
            raise ValueError(f"{name}: include the measured result for this forecast")
    if missing:
        raise ValueError("check the forecast for " + ", ".join(sorted(missing)))
    if forecasts:
        detail.extend(["### Predictions and results",
                       table(["Workflow", "Predicted", "Outcome", "Evidence", "Next estimate"],
                             (f.values() for f in forecasts))])
    for f in forecasts:
        if f["outcome"] in ("better", "worse"):
            notes.append(f"{FORECAST}{f['workflow']} — Expected {f['prediction']}. "
                         f"{f['evidence']} {f['adjustment']}")
            break


def engineering_evidence(data, goals, notes):
    """Keep uncertain estimates linked to the work that could resolve them."""
    objectives = [g for g in goals if g["kind"] == "engineering"]
    methods = {"estimate": "Estimate", "investigate": "Investigate",
               "limit": "Practical limit", "observable": "Observable change"}
    trials = [(line(t["question"], "question"), line(t["outcome"], "outcome"))
              for t in data["investigations"]]
    pending_states = {"improving", "approval needed", "blocked"}
    pending = [q for q, state in trials if state in pending_states]
    owners = {}
    bounds = set()
    if data["version"] >= 12:
        owners = {line(t["question"], "question"): line(t["workflow"], "workflow")
                  for t in data["investigations"]}
        bounds = {q for q, state in trials if state == "optimized"}
        if {owners[q] for q in bounds} & {owners[q] for q in pending}:
            raise ValueError("a practical limit cannot have a pending alternative on the same workflow")
    seen = set()
    for g in objectives:
        name, method, test = g["name"], g["method"], g["test"]
        if method not in methods:
            raise ValueError(f"{name}: unknown objective method")
        target = " ".join(g["target"].lower().split()).rstrip(".")
        if target in {"avoid extra work", "improve performance", "make faster", "reduce duplication",
                      "unknown", "optimize", "no proven saving", "see scorecard"}:
            raise ValueError(f"{name}: give a specific objective or a testable question")
        if method == "estimate" and not re.search(r"\d", target):
            raise ValueError(f"{name}: include a numerical estimate")
        if method == "observable" and any(re.search(
                r"\d\s*(?:ms|s|sec|seconds?|milliseconds?|minutes?|[kmgt]i?b)\b", g[key], re.I)
                for key in ("before", "result", "target")):
            raise ValueError(f"{name}: use a performance method for elapsed time or bytes")
        if (method == "limit") != (g["status"] == "practical limit"):
            raise ValueError(f"{name}: match the limit method to practical limit status")
        matches = [state for question, state in trials if question == test]
        if data["version"] >= 9 and method == "limit" and matches != ["optimized"]:
            raise ValueError(f"{name}: link a practical limit to one optimized investigation with proof")
        if data["version"] >= 12 and method == "limit" and owners.get(test) != name:
            raise ValueError(f"{name}: practical limit proof must cover this workflow")
        if method == "investigate" and g["status"] not in ("unverified", "regressed"):
            raise ValueError(f"{name}: an investigation cannot claim a verified objective")
        if method == "investigate" or (method == "estimate" and g["status"] in
                                       ("open", "constrained", "improving", "unverified")):
            if (len(matches) != 1 or matches[0] in ("achieved", "rejected")
                    or (method == "investigate" and matches[0] == "optimized")
                    or (owners and owners.get(test) != name)):
                raise ValueError(f"{name}: link the test to one investigation explaining the gap")
        proof = tuple(" ".join(g[k].casefold().split()) for k in ("basis", "test"))
        if proof in seen:
            raise ValueError(f"{name}: duplicate objective evidence, explain each workload or use a true alias")
        seen.add(proof)

    if bounds - {g["test"] for g in objectives if g["method"] == "limit"}:
        raise ValueError("link every optimized investigation to its engineering limit")
    if set(owners.values()) - {g["name"] for g in objectives}:
        raise ValueError("use the canonical engineering workflow for each investigation")
    if pending:
        notes.append(f"{INVESTIGATION}{pending[0]}")
    detail = [table(["Workflow", "Method", "Basis", "Confidence", "Decisive test", "Further potential"],
                    ([g["name"], methods[g["method"]], g["basis"], g["confidence"], g["test"],
                      g["potential"]] for g in objectives))]
    comparisons = rows(data, "comparisons", "workflow estimates assumption evidence conclusion".split(),
                       optional=True)
    workflows = {g["name"] for g in objectives}
    if data["version"] >= 13:
        forecast_evidence(data, objectives, detail, notes)
    for c in comparisons:
        if c["workflow"] not in workflows:
            raise ValueError("link each comparison to an engineering objective by workflow")
    if comparisons:
        first = comparisons[0]
        context = f"{first['assumption']} {first['evidence']} " if data["version"] >= 9 else ""
        if not any(note.startswith(FORECAST) for note in notes):
            notes.append(f"{COMPARISON}{first['workflow']} — {context}{first['conclusion']}")
        detail.extend(["### Competing estimates",
                       table(["Workflow", "Estimates", "Disputed assumption", "Evidence", "Conclusion"],
                             (c.values() for c in comparisons))])
    return detail, bool(pending)


def deferred_designs(data, plans):
    """Account for unresolved design choices even before they have a rollout plan."""
    items = rows(data, "deferred", ["opportunity", "route", "evidence", "next"], optional=True)
    proposals = {p["opportunity"] for p in plans}
    routes = {}
    for item in items:
        name, route = item["opportunity"], item["route"]
        if name in routes:
            raise ValueError(f"duplicate deferred design: {name}")
        if route not in ("study", "decision", "blocked", "settled"):
            raise ValueError(f"{name}: unknown design route")
        if route == "decision" and name not in proposals:
            raise ValueError(f"{name}: a rollout decision needs a matching proposal")
        routes[name] = route
    missing = proposals - routes.keys()
    if missing:
        raise ValueError("record the design disposition for " + ", ".join(sorted(missing)))
    return items, set(routes.values())


def render(data, with_links=True, check_archive=False):
    text = ("summary since conditions verdict coverage challenge decision reopen "
            "verification delivery release links").split()
    # Only read-only checks accept older formats. Never invent evidence for past runs.
    archived = check_archive and isinstance(data, dict) and "version" not in data
    legacy = archived and "activity" not in data
    keys = text + ["brief", "history", "goals", "health", "investigations",
                   "modernization", "effort", "ceiling", "rounds"]
    if not archived:
        keys.append("version")
    version = data.get("version", 0) if isinstance(data, dict) else 0
    if type(version) is not int:
        raise ValueError("version must be an integer")
    if version >= 14:
        keys.append("deferred")
    if version >= 13:
        keys.append("forecasts")
    if version >= 12:
        keys.append("secondary")
    if version >= 11:
        keys.append("incidents")
    if version >= 10:
        keys.append("thresholds")
    if version >= 9:
        keys.append("inventory")
    if version >= 8:
        keys.append("comparisons")
    if version >= 5:
        keys.append("recovery")
    if version >= 6:
        keys.append("closing")
    fields(data, keys if legacy else keys + ["activity"], "report")
    if version != 15 and not (check_archive and (archived or 2 <= version <= 14)):
        raise ValueError("use report version 15 for new results")
    audited = version >= 4
    current = version >= 3
    info = {name: line(data[name], name) for name in text}
    brief_keys = ("scope", "progress", "proof")
    history = rows(data, "history", "measure original prior entry final impact".split())
    goal_keys = "kind name result target gap status display".split()
    assessment = version >= 15 and info["delivery"] == "assessment"
    if assessment:
        goal_keys.append("direction")
    if not archived:
        goal_keys.extend(["before", "entry", "change"])
    if audited:
        goal_keys.append("observed")
    estimate = ("kind", ("engineering",), "basis", "confidence", "potential")
    if version >= 8:
        estimate += ("method", "test")
    if version >= 11 and isinstance(data["goals"], list):
        data = dict(data, goals=[measured_goal(g, i) for i, g in enumerate(data["goals"])])
    goals = rows(data, "goals", goal_keys, extra_fields=estimate if version >= 7 else None)
    if version >= 7:
        brief_keys += ("impact",)
    if version >= 10:
        brief_keys += ("validation", "review")
    if version >= 11:
        brief_keys += ("scale",)
    if version >= 14:
        brief_keys += ("discovery",)
    grouped = [g for g in goals if g["display"] == "timing"]
    if version >= 6 and grouped:
        if len(grouped) < 2:
            raise ValueError("share a timing note only across multiple comparable samples")
        brief_keys += ("timing",)
    fields(data["brief"], brief_keys, "brief")
    brief = {k: line(data["brief"][k], f"brief.{k}") for k in brief_keys}
    if version >= 11:
        brief["progress"] += " " + brief["scale"]
    if version >= 14:
        brief["progress"] += "\n\n**What we learned** — " + brief["discovery"]
    if version >= 7:
        if info["summary"] == brief["impact"]:
            raise ValueError("brief.impact must explain the effect of the work")
        info["summary"] = f"{OPENING}{info['summary']} {brief['impact']}"
    if brief["scope"] not in ("broad", "focused"):
        raise ValueError("brief.scope must be broad or focused")
    health = rows(data, "health", "area rating trend finding consequence".split(),
                  extra_fields=None if archived else ("trend", ("better", "worse"), "previous"))
    areas = [item["area"] for item in health]
    if len(areas) != len(set(areas)):
        raise ValueError("duplicate health area")
    if brief["scope"] == "broad" and set(areas) != set(AREAS):
        raise ValueError(f"broad health needs exactly {', '.join(AREAS)}")
    if version >= 8:
        for h in health:
            if h["area"].casefold() == "duplication" and re.search(r"\d", h["finding"]) and re.search(
                    r"\b(?:duplicated?|repeated) (?:tokens|lines|blocks)\b", h["finding"], re.I):
                raise ValueError("explain duplication through a maintenance decision or state the uncertainty")
    trials, outcomes = investigation_rows(data, archived, audited)
    plan_fields = {k: v for k, v in PLAN.items() if not legacy or k not in ("research", "boundary")}
    if version >= 6:
        plan_fields["approval"] = "Rollout decision"
    if current:
        plan_fields["continuation"] = "Where to resume"
    plans = proposal_rows(data, plan_fields, current)
    deferred, routes = deferred_designs(data, plans) if version >= 14 else ([], set())
    delivery = info["delivery"]
    if delivery not in DELIVERY or info["verdict"] not in ("stop", "continue", "pending"):
        raise ValueError("unknown delivery or review verdict")
    complete = delivery in ("local", "no-change", "pushed", "deployed")
    incidents, unresolved = incident_notes(data) if version >= 11 else ([], False)
    if unresolved and delivery not in ("held", "paused", "rolled-back", "pending", "assessment"):
        raise ValueError("unresolved incident: hold delivery, use paused before release or pending during recovery")
    if incidents:
        brief["progress"] += "\n\n" + "\n\n".join(incidents)
    activity, rounds, takeaways, notes = round_history(data, delivery)
    research = {p["research"] for p in plans if not legacy}
    if research - {"open", "complete", "blocked"}:
        raise ValueError("unknown local research status")
    if "open" in research and complete:
        raise ValueError("unfinished local research: run the test or report a pause or hold")
    if "improving" in outcomes and complete:
        raise ValueError("unfinished investigation: continue work or report a pause or hold")
    if version >= 12:
        summary = investigation_summary(data)
        activity += "\n\n" + summary
        rounds.insert(1, summary)
        secondary, reason = secondary_results(data, history)
        if secondary:
            brief["progress"] += "\n\n" + secondary
    groups = {"required": [], "stretch": []}
    titles = {"required": "Required goals", "stretch": "Stretch goals"}
    if version >= 7:
        groups["engineering"] = []
        titles = {"required": "Requirements", "stretch": "Aspirations", "engineering": "Engineering objectives"}
    highlights = []
    failures = {}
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
        regression = status == "regressed" or goal.get("change") == "regressed"
        blocker = required_miss or regression
        if blocker:
            # One verified regression can affect several targets for the same measurement.
            evidence = (goal.get("before"), goal["result"], goal.get("observed"), goal.get("change"))
            prior = failures.setdefault(goal["name"], {})
            shared = version >= 7 and regression and kind not in prior and evidence in prior.values()
            if version >= 5 and prior and not shared:
                raise ValueError("distinguish failed goals by name for separate recovery records")
            prior[kind] = evidence
        label = STATUS[status] if archived else goal_label(goal, version)
        if assessment and not adverse_signal(goal):
            label = {"achieved": "🟢 Holds", "open": "🟡 Gap"}.get(status, STATUS[status])
        if blocker and archived:
            label = "🔴 " + status.capitalize()
        elif required_miss and not label.startswith("🔴"):
            label = "🔴 " + label.split(" ", 1)[1]
        result = goal["result"] if archived or assessment else f"{goal['before']} → {goal['result']}"
        record = [goal["name"], result, goal["target"], goal["gap"], label]
        if assessment:
            record.insert(-1, goal["direction"])
        groups[kind].append(record)
        if version >= 6 and goal["display"] == "timing":
            if (blocker or goal["observed"] != "worse" or goal["change"] not in ("unknown", "unchanged")
                    or status not in ("achieved", "open", "constrained", "practical limit")
                    or (status != "achieved" and goal["entry"] == "met")):
                raise ValueError(f"goals[{i}]: only group inconclusive timings without a new miss")
            label = "🟢 Met †" if status == "achieved" else f"{STATUS[status]} †"
        elif goal["display"] not in ("chat", "detail"):
            raise ValueError(f"goals[{i}]: invalid display")
        if goal["display"] == "chat" or blocker or adverse_signal(goal):
            target = f"{kind.capitalize()} {goal['target']}"
            if version >= 7:
                label_kind = {"required": "Required", "stretch": "Aspiration", "engineering": "Objective"}[kind]
                target = f"{label_kind} · {goal['target']}"
            if assessment:
                target = goal["direction"]
                if kind == "required":
                    label += " · Required"
            highlights.append([goal["name"], result, target, label])

    if version >= 7 and not groups["engineering"]:
        raise ValueError("include an independent engineering objective with its evidence or uncertainty")
    evidence_tables, pending = engineering_evidence(data, goals, notes) if version >= 8 else ([], False)
    if version >= 12:
        limits = {g["name"] for g in goals if g["kind"] == "engineering" and g["method"] == "limit"}
        for g in goals:
            if g["status"] == "practical limit" and g["name"] not in limits:
                raise ValueError(f"{g['name']}: practical limit needs a matching engineering limit")
    failed = set(failures)
    blocked = bool(failed) or unresolved
    if complete and (blocked or info["verdict"] != "stop"):
        raise ValueError("completion conflicts with unresolved checks or depth review")
    if not highlights:
        raise ValueError("choose at least one goal to display in chat")
    recovery = recovery_details(data["recovery"], delivery, failed) if version >= 5 else []
    closing = ""
    if version >= 6:
        held = blocked or delivery in ("held", "rolled-back") or any(
            r["state"] != "resolved" for r in data["recovery"])
        unfinished = pending or "open" in research or "improving" in outcomes or info["verdict"] != "stop"
        if version >= 8 and "blocked" in research:
            unfinished = True
        unfinished = unfinished or bool(routes - {"settled"})
        closing = next_step(data["closing"], delivery, held, plans, unfinished, version)
        if version >= 14:
            needed = {"design": "study", "architecture": "decision"}.get(data["closing"]["kind"])
            if needed and needed not in routes:
                raise ValueError(f"link the recommendation to a deferred design routed to {needed}")
    revisit = f"**Revisit** — {info['reopen']}"
    if version >= 7 and data["closing"]["kind"] == "none":
        closing += f"\n\n{revisit}"
        revisit = ""
    thresholds = []
    if version >= 10:
        closing, thresholds = decision_thresholds(data, closing, info["reopen"])
    decision = f"**{decision_label(data, delivery)}** — {info['decision']}"
    labels = [DELIVERY[delivery]]
    if assessment:
        if not unfinished:
            labels = ["Assessment complete"]
        elif info["verdict"] != "stop" or "open" in research or "improving" in outcomes:
            labels = ["Assessment in progress"]
        elif data["closing"]["kind"] == "architecture":
            labels = ["Assessment ready for decision"]
        else:
            labels = ["Assessment with open questions"]
    if blocked and delivery not in ("held", "rolled-back"):
        labels.append("🔴 Unresolved system checks" if assessment else "🔴 Unresolved checks")
    if not blocked and groups["required"]:
        if assessment:
            labels.append("🟢 Required checks pass in scope")
        elif archived:
            labels.append("🟢 Required goals met")
        elif all(g["entry"] == "met" and not adverse_signal(g)
                 for g in goals if g["kind"] == "required"):
            labels.append("🟢 Requirements maintained")
        else:
            labels.append("🟢 Requirements pass")
    if not blocked and any(g["kind"] == "stretch" and g["status"] != "achieved" for g in goals):
        labels.append("🟡 Aspirations open" if version >= 7 else "🟡 Stretch goals open")
    if not blocked and any(g["kind"] == "engineering" and g["status"] not in ("achieved", "unverified")
                           for g in goals):
        labels.append("🟡 Capability gaps" if assessment else "🟡 Engineering objectives open")
    elif pending and not blocked:
        labels.append("🟡 Investigation open")
    headline = "**" + " · ".join(labels) + "**"
    same_start = all(h["prior"] == h["entry"] for h in history)
    baseline = ["Prior / entry", "Final"] if same_start else ["Prior", "Entry → final"]
    parts = [
        headline, info["summary"], brief["progress"],
        f"**Since last run** — {info['since']}", "### Historical evidence" if assessment else "### Changes and progress",
        table(["Measure", "Original", *baseline, "Impact"],
              ([h["measure"], h["original"], h["prior"],
                h["final"] if same_start else f"{h['entry']} → {h['final']}", h["impact"]]
               for h in history)),
    ]
    if version >= 12:
        parts.append(f"**Selection of secondary results** — {reason}")
    columns = (["Capability", "Current state", "Target", "Margin or gap", "Recommended direction", "Status"]
               if assessment else ["Workflow", "Result" if archived else "Before → now", "Target", "Margin or gap", "Status"])
    for kind, records in groups.items():
        if records:
            parts.extend([f"### {titles[kind]}", table(columns, records)])
    if version >= 8:
        parts.extend(evidence_tables)
        if version >= 9:
            parts.extend(["### Workflow coverage", workflow_coverage(data, goals)])
    elif version == 7:
        parts.append(table(["Workflow", "Basis for the objective", "Confidence", "Further potential and next test"],
                           ([g["name"], g["basis"], g["confidence"], g["potential"]]
                            for g in goals if g["kind"] == "engineering")))
    if version >= 7:
        parts.append("You can change or pin these objectives. A miss alone never blocks delivery. Confirmed regressions still do.")
    if "timing" in brief:
        parts.append(f"{TIMING_WARNING} — {brief['timing']}")
    parts.extend([
        info["conditions"], "### Codebase health",
        health_table(health, detailed=True),
        *rounds, "### Experiments and discoveries",
        table([k.capitalize() if k != "question" else "Investigation" for k in trials[0]],
              (t.values() for t in trials)),
    ])
    files = {}
    if deferred:
        parts.extend(["### Deferred design decisions",
                      table(["Opportunity", "Disposition", "Evidence and constraint", "Next step or trigger"],
                            (item.values() for item in deferred))])
    if plans:
        title = "### Modernization · separate approval needed" if legacy else "### Modernization proposals"
        parts.extend([title,
                      table(["Opportunity", "Projected impact", "Decision needed"],
                            ([p["opportunity"], p["benefit"], proposal_decision(p) if current else p["approval"]]
                             for p in plans))])
        detail = ["# Modernization proposals", "Planning only. No rollout or migration is authorized."]
        for i, plan in enumerate(plans, 1):
            detail.append(f"## {i}. {plan['opportunity']}")
            for key, title in plan_fields.items():
                if key == "opportunity":
                    continue
                if key == "approval" and (plan.get("research") == "open" or
                                          (current and plan["research"] == "blocked")):
                    title = "Possible later decision"
                detail.append(f"**{title}** — {plan[key]}")
                if key == "research" and current:
                    detail.append(plan["checks"])
        files["modernization.md"] = "\n\n".join(detail) + "\n"
    if thresholds:
        parts.extend(["### When to investigate again",
                      table(["Condition", "Evidence for the threshold", "Decision it changes"],
                            (item.values() for item in thresholds))])
    parts.extend([
        *recovery, "### Stopping decision",
        f"**Independent review · {info['verdict']}** — {info['coverage']}",
        f"**Case for continuing** — {info['challenge']}",
        f"{decision} {revisit}".rstrip(),
        "### Verification and delivery", info["verification"], info["release"],
    ])
    if closing:
        parts.append(closing)
    parts.append(info["links"])
    files["final-report.md"] = "\n\n".join(parts) + "\n"
    files["chat.md"] = chat_report(info, brief, health, highlights, headline, activity, plans, with_links,
                                   takeaways, notes, decision, closing, assessment=assessment,
                                   visual=version >= 15 and "](executive.html)" in info["links"])
    return files


def linked_reply(chat, run):
    """Convert only the generated footer links. Keep all local paths out of saved reports."""
    body, footer = chat.rstrip("\n").rsplit("\n", 1)
    def absolute(match):
        return "](" + quote((run.resolve() / match[1]).as_posix(), safe="/:") + ")"
    footer = re.sub(r"\]\((final-report\.md|modernization\.md|executive\.html)\)", absolute, footer)
    return f"{body}\n{footer}\n"


def check_reply(chat, draft, run=None):
    """Preserve tables and decision context while allowing host-specific footer links."""
    def tables(text):
        blocks = []
        active = False
        for row in text.splitlines():
            if row.startswith("|"):
                if not active:
                    blocks.append([])
                blocks[-1].append(row)
                active = True
            else:
                active = False
        return blocks

    if tables(chat) != tables(draft):
        raise ValueError("reply tables differ: copy all rows and status labels verbatim from chat.md")
    intro = chat.splitlines()[:3]
    if any(row.startswith(OPENING) for row in intro) and draft.splitlines()[:3] != intro:
        raise ValueError("lead with the generated headline and plain-language summary")
    if NEXT_HEADING in chat.splitlines():
        def conclusion(text):
            lines = text.strip().splitlines()
            if lines.count(NEXT_HEADING) != 1:
                raise ValueError("expected one closing recommendation")
            # Only footer link destinations may change in the conclusion.
            lines[-1] = re.sub(r"\]\([^)]+\)", "]()", lines[-1])
            return lines[lines.index(NEXT_HEADING):]

        for row in chat.splitlines():
            if row.startswith((INVESTIGATION, COMPARISON, FORECAST, ARCHITECTURE)) and row not in draft.splitlines():
                raise ValueError("reply omits the investigation or estimate check or architecture change")
            if row.startswith((TIMING_WARNING, "**Why I ", "**Decision**")) and row not in draft.splitlines():
                raise ValueError("reply omits or changes the timing note or stopping reason")
        if conclusion(chat) != conclusion(draft):
            raise ValueError("reply must end with the generated next step before links")
    if run is not None:
        message = draft if draft.endswith("\n") else draft + "\n"
        if message not in (chat, linked_reply(chat, run)):
            raise ValueError("reply differs from chat.md: send the entire checked reply with its report links")


def project_path(base, name, *, record=False):
    """Check each component before following it. Never open a link target."""
    root = Path.cwd()
    path = Path(name)
    if root == root.parent:
        raise ValueError("run --links from the project's own directory")
    if path.anchor:
        raise ValueError(f"expected a relative link: {name}")
    for part in path.parts:
        base = base / part if part != ".." else base.parent
        if (base != root and root not in base.parents) or base.is_symlink():
            raise ValueError(f"outside project or symlink: {name}")
    if not base.is_file() and (record or not base.is_dir()):
        raise ValueError(f"missing file: {name}")
    return base


def record_path(source):
    root = Path.cwd()
    return project_path(root, source.absolute().relative_to(root), record=True)


def check_index(text, data):
    """Find current benchmark rows missing from a broad run's inventory."""
    if data.get("version", 0) < 9 or data["brief"]["scope"] != "broad":
        return
    names = set()
    in_table = False
    for row in text.splitlines():
        if not row.strip().startswith("|"):
            in_table = False
            continue
        cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
        first = cells[0]
        if first.casefold() in ("measure", "measurement", "workflow") and any(
                re.match(r"^(goal|target)\b", cell, re.I) for cell in cells[1:]):
            in_table = True
        elif in_table and first and not re.fullmatch(r":?-+:?", first):
            names.add(re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", first).strip("*`"))
    missing = names - {item["workflow"].strip() for item in data["inventory"]}
    if missing:
        raise ValueError(f"current benchmarks missing from inventory: {', '.join(sorted(missing))}")
    if data["version"] >= 11:
        for item in data["inventory"]:
            if item["coverage"] == "alias" and item["workflow"].strip() in names:
                raise ValueError(f"{item['workflow']}: current benchmark cannot be an alias")


def check_links(run, index, generated, data, *, before_push=False):
    """Check inline file links in the current handoff, without crawling their targets."""
    if data.get("version", 0) >= 15:
        visual = run / "executive.html"
        if "](executive.html)" in generated["chat.md"].splitlines()[-1]:
            if not record_path(visual).stat().st_size:
                raise ValueError("empty executive.html")
        elif visual.is_symlink() or visual.exists():
            raise ValueError("include [Visual executive report](executive.html) in links")
    for source in [index, run / "state.md", *(run / name for name in generated)]:
        path = record_path(source)
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[ \t]*$", "", text, flags=re.S | re.M)
        if source == index:
            text = re.split(r"(?im)^## +History *$", text, maxsplit=1)[0]
            check_index(text, data)
        text = re.sub(r"`[^`\n]*`", "", text)
        targets = set()
        for dest in re.findall(r"\]\(([^)\n]*)\)", text):
            dest = re.sub(r"""[ \t]+(?:"[^"]*"|'[^']*')$""", "", dest.strip())
            if dest.startswith("<") and dest.endswith(">"):
                dest = dest[1:-1]
            elif re.search(r"\s", dest):
                raise ValueError(f"{source}: encode spaces in link destinations or use angle brackets")
            if not dest or dest.lower().startswith(("https://", "http://", "mailto:", "#")):
                continue
            try:
                targets.add(project_path(path.parent, unquote(dest.split("#")[0].split("?")[0])))
            except ValueError as exc:
                raise ValueError(f"{source}: {exc}") from exc
        if before_push and source == run / "state.md" and run / "final-report.md" not in targets:
            raise ValueError("link final-report.md from the run's state.md before pushing")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="run's report.json or - for standard input")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="replace generated files beside report.json")
    mode.add_argument("--check", action="store_true", help="check saved files against report.json")
    parser.add_argument("--links", type=Path, metavar="INDEX",
                        help="with --check, check current local file links from the project root")
    stage = parser.add_mutually_exclusive_group()
    stage.add_argument("--before-push", action="store_true",
                       help="require current verified local reports before Full Send")
    stage.add_argument("--reply", metavar="OUTCOME", choices=sorted(DELIVERY.keys() - {"pending"}),
                       help="with --check --links, require the observed final outcome and print the reply")
    mode.add_argument("--check-reply", metavar="DRAFT", help="validate the complete reply in a draft path or -")
    args = parser.parse_args()
    if args.links and not args.check:
        parser.error("--links requires --check")
    if args.reply and not args.links:
        parser.error("--reply requires --check --links")
    if args.before_push and not args.links:
        parser.error("--before-push requires --check --links")
    path = Path(args.input)
    if args.input == "-" and (args.write or args.check or args.check_reply):
        parser.error("file operations require report.json")
    try:
        if args.links:
            path = record_path(path)
        raw = sys.stdin.read() if args.input == "-" else path.read_text(encoding="utf-8")
        data = json.loads(raw, object_pairs_hook=unique_object)
        files = render(data, with_links=args.input != "-",
                       check_archive=(args.check and not (args.reply or args.before_push)) or bool(args.check_reply))
        if args.before_push and (data["delivery"] != "local" or not data["activity"]["checkpoints"]):
            raise ValueError("before pushing require local delivery with a verified checkpoint")
        if args.reply and data["delivery"] != args.reply:
            raise ValueError(f"record the actual delivery outcome {args.reply} before the final reply")
        if args.check_reply:
            draft = (sys.stdin.read() if args.check_reply == "-"
                     else Path(args.check_reply).read_text(encoding="utf-8"))
            check_reply(files["chat.md"], draft, path.parent if data.get("version", 0) >= 10 else None)
            return
        if args.write or args.check:
            if path.name != "report.json":
                parser.error("file operations require report.json")
            if "modernization.md" not in files and path.with_name("modernization.md").exists():
                raise ValueError("stale modernization.md, reconcile or archive the prior proposal")
            if args.links:
                check_links(path.parent, args.links, files, data, before_push=args.before_push)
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
        if args.before_push:
            print("Verified local Streamline reports and links. Release approval remains separate.")
        elif args.reply:
            reply = linked_reply(files["chat.md"], path.parent)
            check_reply(files["chat.md"], reply, path.parent)
            sys.stdout.write(reply)
        elif not args.check:
            sys.stdout.write(files["chat.md"])
            if args.input == "-":
                sys.stdout.write("\n" + files["final-report.md"])
                if "modernization.md" in files:
                    sys.stdout.write("\n" + files["modernization.md"])
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
