# Lessons from earlier reviews

- Measure before planning. A team can design an elaborate cache for a step
  that accounts for almost none of the delay. Trace the full workflow first.
- Sample each event that drives cost. An interactive save can be cheap
  while a scheduled sync repeatedly rebuilds the same data. Check whether
  the schedule matches how often the source actually changes.
- Ask reviewers to reproduce a failure. A replay can uncover stale data
  on retries or a downstream change outside a proposed update range.
  Check what a log field actually measures before relying on its name.
- Resolve implementation details with evidence. Extra voting rounds rarely
  justify their cost when the remaining disagreement is narrow.
- Explain choices in terms of outcomes the user can observe. Preserve
  project-specific evidence in that project's run record.
