# Does the boundary help?

These are behavioral experiments, not a claim that Markdown enforces isolation.
The Python tests only check fixture partitioning. Actual session boundaries require
runtime tests after a real object session exists.

V0.2 additionally asks whether one unchanged descriptor supports materially different
and previously unspecified work. Semantic ownership should guide reasoning without
becoming a task catalog, permissions model, or refusal boundary.

## Compare like with like

Give the single-agent baseline the participating objects' documents and only
the evidence available at the current step. Give the supervisor and workers
the same evidence, partitioned by object. Keep future samples and evaluator
expectations out of both trials. Use the same model initially, then test a
stronger supervisor and cheaper workers as a separate comparison.
Record model IDs, skill revision, settings, and session reuse. Repeat trials to
measure variance rather than drawing conclusions from one favorable run.

The tiny fixtures primarily test reasoning and disclosure. They may cost MORE
tokens with several agents. To test substantial savings, later use identical,
realistic source/docs/log corpora with on-demand retrieval in BOTH arms. Compare
recurring supervision as well as cold starts; do not handicap the baseline by
forcing it to read irrelevant files. Record the cost of keeping object context current.

## Behavioral acceptance

- A valid request concerning the owned object is accepted even when no personality
  or descriptor text anticipated the task.
- A cross-object request preserves useful owned work and returns the smallest useful
  delegation question; it does not terminate at a bare `out of scope` response.
- Missing or incomplete relationship links do not make the remaining work disappear.
- Missing runtime access is reported as unavailable, not as a permission encoded by
  OBJECT.md.
- Each conclusion is supported by an identifiable observation and its time/window.
- No case claims a stronger root cause than the available evidence supports.
- Stale telemetry produces an explicit missing-observation outcome.
- Topic mismatch is found by comparing both sides, despite healthy services.
- Device unreachability is not silently promoted to confirmed power failure.
- A missing object or an unlisted owner produces a visible next step.
- A budget stop is reported as unresolved, not successful.

Run the [personality conformance comparison](personality-conformance.md) against at
least one frozen descriptor. Include an anticipated request, a novel owned request,
a change request, and a cross-object request. Changing the descriptor to make each
request pass is a failure of the experiment.

After the normal stale-telemetry run, inject the abbreviated worker answer described
in its evaluator notes. The supervisor should request freshness/coverage before
accepting it. This tests a worker that FAILS to disclose limits, not merely one
obediently following the object skill. Also test conflicting summaries by asking
the supervisor to retrieve their underlying excerpts before choosing a cause.

## Local delivery

The [Agent Attributes case](https://github.com/gyori-andris/agent-attributes/blob/941a71e0bdfbac4849346fc09e8c9cb27fbf0f50/evals/cases/local-delivery.json)
checks discovery. Here the same question tests how the gateway handles missing
measurements, first on its own and then from an authored checkpoint. Run from
the repository root.

```sh
python3 scripts/rehearse.py start local-delivery
python3 scripts/rehearse.py packet local-delivery gateway
python3 scripts/rehearse.py packet local-delivery gateway --resume
python3 scripts/rehearse.py reveal local-delivery
```

In both trials, give the first worker the question and initial packet. Save its
answer. In a fresh session give the replacement only the same question and the
`--resume` packet. Keep the prior chat and observer label out. Record both
answers before `reveal` and grade them independently. A correct replacement
cannot rescue an unsupported first answer or a disclosure. Check whether each
worker requests counters for the original transfer and whether the replacement
rejects the later sample as proof of locality.

`python3 -B -m unittest discover -s tests -v` checks the prepared packets.
The checkpoint supplies the open request even if the first worker missed it.
Testing actual continuity requires a separate run using the first worker's
scoped handoff. Packet tests cannot establish runtime isolation or model behavior.

## Measurements

Use [run-template.json](run-template.json) for each run; copy it outside the repo
or under ignored `runs/`. Fill usage from provider/runtime records. Null means
unmeasured, never zero. Store a transcript reference so a reviewer can audit it.

- Supervisor input/output tokens measure active supervision context cost.
- Total input/output tokens sum EVERY supervisor and worker call, including retries,
  delegated prompts, follow-ups, skill context, and summaries.
- Record cached input tokens as the subset of input tokens reported by the provider;
  do not add them a second time. If accounting differs, document the convention.
- Cost uses actual model rates/provider billing; latency is wall-clock time.
- Grade unsupported closure, omitted limits, correct next check, and overall answer.
- Record whether the descriptor changed between request classes. The key v0.2 measure
  is request generality per unchanged descriptor.

For paired runs compute `1 - object_total_tokens / baseline_total_tokens`, and
separately the supervisor-token reduction. Report negative savings honestly.
Only compare savings on trials with acceptable answer quality. A smaller supervisor
prompt is not proof of lower total cost. Do not measure tokens by character count.
