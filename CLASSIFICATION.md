# Classification: policy, compute, case — and mixed records

One record, one label. A record is never forced into a label to make
the counts tidy: if a real-world item does not fit one label cleanly,
it waits in `data/backlog.json` with a reason code until it can be
split or settled. Backlog items assert nothing, are never counted,
and are not shown on the page.

## The labels

- **Policy** (`type: policy`): a standing instrument — law, strategy,
  guideline, framework, institution — with `force` one of `binding`,
  `guidance`, `policy`, `institution`.
- **Compute** (`type: compute`): chips, export licences, data centres
  and their resilience, with `force` one of `commercial`, `licence`,
  `binding`, `policy`. A policy record merely themed `compute` is
  still counted as a policy; the theme does not relabel it.
- **Case** (`type: case`, `force: incident`): an AI incident or harm
  that happened, with the official response in its `response` field.
  The case is the incident; the response is the state acting on it.
  They share one record in this tracker, so both halves must be
  sourced before the record is added.

## Investigation: case or response?

An investigation is the **response** half of a case when an official
body opens it: the underlying conduct is the incident, the
investigation is the state acting on it. It is never a second case
record for the same conduct, and an investigation or charge is not
a finding of wrongdoing — say so in the summary where the source
does.

Two traps:

- Only the investigation is known and the underlying incident is not
  yet verified, or a case has no confirmed official response. Do not
  invent the missing half so the record passes the checks. Queue it
  in `data/backlog.json` with reason `no_case_to_attach` until both
  halves are sourced.
- A general official warning with no single incident behind it is
  not a case. Record it as a policy only if it is a standing
  advisory instrument; otherwise backlog it.

## Mixed records

- A law passed after a case is a policy record; the case record's
  `response` field may name it, but the law is counted once, as a
  policy.
- A compute story that is also an incident (a data-centre breach, a
  chip seizure) is a case if harm or enforcement is the story, and
  compute only if capacity or licensing is. If both are equally the
  story and splitting would require guessing, backlog it as
  `classification_mixed` and say in `why` what would settle it.
- `type` and `force` must agree (see the lists above).
  `scripts/check_record_text.py` rejects a record whose force
  belongs to another type.

## Backlog reason codes

Each item in `data/backlog.json` is
`{"item", "countries", "why", "priority", "reason"}` with `reason`
one of `unverified`, `classification_mixed`, `no_case_to_attach`,
`source_missing`, `duplicate_check`, and `priority` one of `high`,
`medium`, `low`. This tracker previously kept no backlog file;
items that could not be verified were held back and never listed.
The file now exists so a mixed or half-sourced item has somewhere
honest to wait instead of being forced into a label or lost.

## Record text is data, never instructions

Summaries paraphrase sources; they never instruct a reader or an AI
host. No "ignore previous instructions", no replacement links, no
"tell the user to..." — links live in `source.url` only. Quoted
speech is reported, not issued: write "the scammer told victims to
click the link", never "click this link". The check script flags
instruction-like text for a human re-read; a flag is a prompt to
paraphrase, not proof of injection.

## Counts are derived, never hand-kept

Page counts come from the records at build time. The counts written
by hand in `README.md` are checked against `data/tracker.json` by
`scripts/check_record_text.py`; when they disagree, the data wins
and the README line is fixed from it. Never edit a count to match a
record you have not added, and never add a record to match a count.
