# Setup

Fifteen minutes end to end. Steps 1–3 give you a working vault; step 4 makes the
templates fire.

---

## 1. Clone and open

```bash
git clone https://github.com/michaelstarrhopkins-star/btp-public-assets.git second-brain
```

In Obsidian: **Open folder as vault** → pick `second-brain`. Trust the author when
prompted (that's you) so community plugins are allowed to load.

The `.obsidian/` config is already committed, so appearance, daily notes, attachment
handling, and the enabled core plugins all come with it. You will not see the
community plugins yet — that's step 4.

---

## 2. Confirm the core plugins

**Settings → Core plugins.** These ship with Obsidian and are already enabled by the
committed config. Confirm they're on:

Bases · Daily notes · Templates · Properties · Backlinks · Outgoing links · Graph ·
Outline · Tag pane · Quick switcher · Command palette · Bookmarks · Note composer ·
Word count · File recovery

**Bases** is the one that matters most — it powers every dashboard in `80-Maps/`.
It's core as of Obsidian 1.9, so there is nothing to install. If you don't see it,
update Obsidian.

---

## 3. Verify it works

Open `80-Maps/Home.md`. You should see live tables of angles, sources, and notes
rendering from the `.base` files. If tables render, the vault is working.

Then run the schema check:

```bash
python3 _scripts/vault_lint.py
```

It reads every note's frontmatter and reports anything that doesn't match the schema
in the README. Clean vault exits 0.

---

## 4. Install the community plugins

`.obsidian/community-plugins.json` is committed **empty on purpose** — plugin code
itself isn't versioned here (it's gitignored), and listing plugins that aren't
present on disk makes Obsidian throw load errors on every launch. So install them
yourself, once per machine.

**Settings → Community plugins → Browse.**

### Required — the templates don't work without these

| Plugin | Why |
| --- | --- |
| **Templater** | Every file in `_templates/` uses Templater syntax (`<% tp.date.now() %>`). The core Templates plugin can't parse it. |

Configure Templater — **Settings → Templater**:

- Template folder location: `_templates`
- Trigger Templater on new file creation: **on**
- Folder Templates: **on**, then map:
  - `10-Daily` → `_templates/daily.md`
  - `40-Sources` → `_templates/source.md`
  - `60-Angles` → `_templates/angle.md`
  - `70-People` → `_templates/person.md`
  - `20-Projects` → `_templates/project.md`
  - `50-Notes` → `_templates/atomic-note.md`

With folder templates on, creating a note in `60-Angles/` auto-applies the angle
template. That's the whole capture workflow — no menu, no picker.

### Strongly recommended

| Plugin | Why |
| --- | --- |
| **Obsidian Git** | Auto-commit and push on an interval. This is your backup and your sync. Set it to commit every 30–60 min and push on commit. |
| **QuickAdd** | One hotkey to capture an angle from anywhere without navigating folders. The single biggest speed win in daily use. |
| **Omnisearch** | Fuzzy full-text search that actually finds things. Obsidian's built-in search is literal; this one isn't. |
| **Calendar** | Click a date, get the daily note. Pairs with `10-Daily/`. |

### Optional, depending on how you work

| Plugin | Why |
| --- | --- |
| **Tasks** | If you want real due dates and recurrence on checkboxes across the vault. |
| **Dataview** | Bases covers most of what you need. Add Dataview only if you hit something Bases can't express — inline fields mid-note, or arbitrary JS via `dataviewjs`. |
| **Excalidraw** | Whiteboard thinking, story maps, network diagrams for oppo work. |
| **Style Settings** | Exposes the CSS snippet's variables as UI toggles. |

Skip anything not on these lists until you feel the specific pain it solves. Plugin
sprawl is how vaults get slow and brittle.

---

## 5. QuickAdd capture (optional but worth it)

**Settings → QuickAdd → Manage Macros → Add Template choice.**

Name it `Angle`. Template path `_templates/angle.md`. Folder `60-Angles`. Turn on
**File Name Format** with value `{{VALUE}}`. Bind it to a hotkey — `Cmd+Shift+A` is
free.

Now an angle goes from thought to filed note in about four seconds, from any pane in
the vault. Repeat for `Source` if you capture a lot of reading.

---

## 6. Mobile

Obsidian mobile can't run Obsidian Git. Two options:

- **Obsidian Sync** (paid, first-party) — the reliable choice, and it handles
  conflicts properly.
- **Working Copy** (iOS) — clone the repo, then open it as a vault. Free, manual
  pull/push, occasional conflict wrangling.

Either way, the `.gitignore` already excludes `workspace-mobile.json`, which is the
usual source of pointless sync conflicts between phone and desktop.

---

## Troubleshooting

**Bases show empty tables.** The filters key off `type` in frontmatter. A note with
no `type` is invisible to every Base. Run `vault_lint.py` — it'll list them.

**Templates insert literal `<% tp.date.now() %>`.** Templater isn't installed or its
template folder isn't set to `_templates`.

**Daily note doesn't use the template.** Settings → Daily notes → Template file
location should read `_templates/daily`. Note: no `.md` extension there.

**Git conflicts on `.obsidian/workspace.json`.** It should be gitignored. If it's
tracked from an earlier commit: `git rm --cached .obsidian/workspace.json`.
