---
type: note
created: <% tp.date.now("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
status: evergreen
tags:
  - review
topic: []
up:
  - "[[Home]]"
related: []
---

# Weekly review — <% tp.date.now("YYYY-[W]WW") %>

Twenty minutes. Do it in order; the order is what makes it fast.

## 1. Empty the inbox — to zero

Every item becomes a source note, an angle, an atomic note, a task on a project, or
trash. "Leave it for next week" is not one of the options.

```base
filters:
  and:
    - 'file.inFolder("00-Inbox")'
    - 'file.ext == "md"'
views:
  - type: table
    name: Inbox
    order:
      - file.name
      - file.ctime
    sort:
      - property: file.ctime
        direction: ASC
```

## 2. Advance or kill every angle

An angle that hasn't moved in two weeks is telling you something. Believe it, and set
`killed_reason`.

```base
filters:
  and:
    - 'note.type == "angle"'
    - 'note.status != "shipped"'
    - 'note.status != "killed"'
    - 'file.mtime < today() - "14d"'
views:
  - type: table
    name: Stalled angles
    order:
      - file.name
      - status
      - heat
      - file.mtime
    sort:
      - property: file.mtime
        direction: ASC
```

## 3. Check the pipeline for slippage

```base
filters:
  and:
    - 'note.type == "project"'
    - 'note.status == "active"'
views:
  - type: table
    name: Active projects
    order:
      - file.name
      - due
      - area
    sort:
      - property: note.due
        direction: ASC
```

## 4. Mine unread sources

Anything that's sat unread for a fortnight either gets read now or gets deleted. A
reading list you never read is just guilt with a filename.

```base
filters:
  and:
    - 'note.type == "source"'
    - 'note.status == "unread"'
views:
  - type: table
    name: Unread
    order:
      - file.name
      - outlet
      - published
      - credibility
    sort:
      - property: note.published
        direction: DESC
```

---

## Questions

**What shipped this week?**

<% tp.file.cursor() %>

**What did I learn that changed my mind about something?**

**What am I avoiding, and why?**

**What's the one thing for next week?**
