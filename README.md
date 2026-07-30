# Second Brain

An Obsidian vault built for political writing, opposition research, and newsletter
production. PARA for structure, Zettelkasten for thinking, MOCs and Bases for
navigation.

> **This repository is public.** Everything you commit here is visible to anyone.
> Sensitive material — client work, unpublished sourcing, contact details,
> contracts, oppo research on private individuals — goes in `99-Private/`, which is
> gitignored and never leaves your machine. See [Public repo rules](#public-repo-rules).

New here? Read [SETUP.md](SETUP.md) first — it walks through opening the vault and
installing the plugins the templates depend on.

---

## The shape of it

Twelve top-level folders, never more than two levels deep. Folders answer *"where
does this live?"* Tags and links answer *"what is this about?"*

| Folder | Holds | Lifecycle |
| --- | --- | --- |
| `00-Inbox/` | Raw capture. Unsorted, unprocessed, no rules. | Empty it weekly |
| `10-Daily/` | Daily notes. Log, scratchpad, capture surface. | Append-only |
| `20-Projects/` | Things with a finish line and a date. | Archive when done |
| `30-Areas/` | Ongoing responsibilities with no end date. | Permanent |
| `40-Sources/` | Literature notes — one per article, report, clip, interview. | Permanent |
| `50-Notes/` | Permanent atomic notes. One idea each. **The actual brain.** | Permanent, always growing |
| `60-Angles/` | The angle bank. Story ideas from seed to shipped. | Archive when shipped or killed |
| `70-People/` | Entity notes — politicians, operatives, editors, clients. | Permanent |
| `80-Maps/` | Maps of Content and Bases. The navigation layer. | Permanent |
| `90-Archive/` | Finished, dead, or cold. Nothing is deleted. | Terminal |
| `_templates/` | Templater templates. | System |
| `_attachments/` | Images and files. | System |

`99-Private/` is created on demand and gitignored. Date-stamped folders at the root
(`2026-06-24/`) predate the vault — they're published newsletter assets served from
this repo's raw URLs. Leave them where they are; moving one breaks a live image in an
already-published issue.

**The nesting rule:** if you need a third level of folders, you actually need a tag
or a MOC. Links beat hierarchies.

---

## How work moves through it

```
capture → triage → develop → connect → ship
```

**Capture.** Everything lands in `00-Inbox/` or today's daily note. No decisions at
capture time — that's the whole point. Speed over structure.

**Triage.** Once a week, empty the inbox. Each item becomes a source note, an angle,
an atomic note, a task on a project, or trash. Nothing stays in the inbox longer
than seven days.

**Develop.** Source notes (`40-Sources/`) capture what someone *else* said, in your
words, with the citation intact. Atomic notes (`50-Notes/`) capture what *you* think.
Keep them separate — the discipline is the value.

**Connect.** An idea earns a permanent note the second time you reach for it. That
second reach is the signal it's durable. Link it up, hang it off a MOC, move on.

**Ship.** Angles (`60-Angles/`) run `seed → researching → drafted → shipped` (or
`killed`). A shipped angle records where it ran. A killed angle records why —
that record is worth as much as the win.

---

## Atomic notes, concretely

- **One note, one idea.** If two H2s feel like separate topics, they are. Split it.
- **300–700 words.** Longer means you're writing an essay, not a note.
- **Title the claim, not the topic.** `Defense spending functions as bipartisan
  welfare` beats `Defense spending`. A title that makes an assertion is a note you
  can actually use in an argument.
- **Write it so it stands alone.** In two years the surrounding context is gone.
- **Link generously.** An unlinked note is a note you'll never find again. Every
  permanent note gets at least one `up::` link to a MOC.

---

## Property schema

Consistent frontmatter is what makes the Bases in `80-Maps/` work. Every note gets
`type`, `created`, and `status`. The rest depends on the type.

**Shared by everything**

| Property | Type | Values |
| --- | --- | --- |
| `type` | text | `note` `source` `angle` `person` `project` `area` `daily` `moc` |
| `created` | date | `YYYY-MM-DD` |
| `updated` | date | `YYYY-MM-DD` |
| `status` | text | see per-type below |
| `tags` | list | lowercase, no spaces |
| `topic` | list | policy domain — `defense` `labor` `elections` `courts` … |
| `up` | list | link to parent MOC |
| `related` | list | links |

**Per type**

| Type | Statuses | Extra properties |
| --- | --- | --- |
| `note` | `seed` `developing` `evergreen` | — |
| `source` | `unread` `read` `mined` | `author` `outlet` `url` `published` `credibility` (1–5) `verified` |
| `angle` | `seed` `researching` `drafted` `shipped` `killed` | `hook` `heat` (1–5) `format` `target` `shipped_url` `killed_reason` |
| `person` | `watching` `active` `cold` | `role` `party` `jurisdiction` `affiliation` `last_contact` |
| `project` | `active` `paused` `done` | `due` `area` `outcome` |
| `area` | `active` `dormant` | `owner` |
| `daily` | `logged` | — |
| `moc` | `evergreen` | — |

`credibility` and `heat` are 1–5 integers. `verified` is a boolean and means *you
personally checked the primary source* — not that it sounded right.

Run `python3 _scripts/vault_lint.py` to check the whole vault against this schema.

---

## The Bases

Live database views in `80-Maps/`. These are the dashboards — they need no
maintenance, they just reflect whatever your frontmatter says.

| Base | What it answers |
| --- | --- |
| `Angle Bank.base` | What can I write today? What's hot, what's stalled, what died and why? |
| `Source Library.base` | What have I read, what's unmined, what's unverified? |
| `Pipeline.base` | What's due, what's slipping, what's parked? |
| `People.base` | Who am I tracking, and when did I last touch them? |
| `Note Garden.base` | What's still a seed, and which notes are orphaned? |
| `Inbox Triage.base` | What's rotting in the inbox? |

Bases ships with Obsidian — nothing to install. Start at `80-Maps/Home.md`.

---

## Review cadence

The system decays without this. It's the only part that takes discipline.

**Daily (2 min).** Open the daily note. Capture. Before closing, move anything worth
keeping out of the log and into a real note.

**Weekly (20 min).** Run `_templates/weekly-review.md`. Empty the inbox to zero.
Advance or kill every angle that's been sitting. Check `Pipeline.base` for slippage.

**Monthly (45 min).** Promote `seed` notes that earned it. Archive finished projects.
Prune orphans in `Note Garden.base`. Kill angles that have gone cold — a stale angle
bank is worse than an empty one, because you stop trusting it.

---

## Public repo rules

This vault lives in a public repository. Before you commit, assume a reporter, an
opponent, and a client will all read it.

**Never commit:** client deliverables or contracts · oppo research on private
individuals · unpublished sourcing or confidential tips · anyone's contact details ·
API keys, tokens, credentials · anything a source shared in confidence · draft
material you haven't cleared.

**Fine to commit:** your own thinking · notes on published, public reporting ·
public-figure entity notes built from public record · templates, structure, tooling.

Everything in the first list goes in `99-Private/`. It's gitignored. If you're
unsure which list something belongs on, it belongs in `99-Private/`.

The distinction that matters for `70-People/`: a sitting senator's voting record is
public record. A private citizen's home address is not, no matter where you found it.
