---
type: daily
created: <% tp.date.now("YYYY-MM-DD", 0, tp.file.title, "YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
status: logged
tags:
  - daily
topic: []
up:
  - "[[Home]]"
related: []
---

# <% tp.date.now("dddd, D MMMM YYYY", 0, tp.file.title, "YYYY-MM-DD") %>

← [[<% tp.date.now("YYYY-MM-DD", -1, tp.file.title, "YYYY-MM-DD") %>]] · [[<% tp.date.now("YYYY-MM-DD", 1, tp.file.title, "YYYY-MM-DD") %>]] →

## Focus

The one thing that has to happen today.

- <% tp.file.cursor() %>

## Log

Timestamped capture. Fast and messy is correct here — triage happens later.

-

## Caught

Anything worth keeping. At end of day, each of these either becomes a real note or
gets deleted. Nothing survives in the log by default.

- [ ]

## Shipped

What actually went out the door today.

-

---

## Open loops

```base
filters:
  and:
    - 'note.type == "angle"'
    - 'note.status == "researching" || note.status == "drafted"'
views:
  - type: table
    name: Angles in flight
    limit: 8
    order:
      - file.name
      - status
      - heat
      - format
    sort:
      - property: note.heat
        direction: DESC
```
