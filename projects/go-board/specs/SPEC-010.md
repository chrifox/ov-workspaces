+++
id     = "SPEC-010"
title  = "The hosted board is the default source of tickets and attachments; local is opt-in"
status = "draft"
+++
## Problem
Tickets can still live in local files, and attachments only ever do. The owner wants the board to be the one source of truth by default, but some projects (work ones) must never leave the PC.

## Decisions
- Each project stores its tickets, specs, docs and attachments on the board, unless **local storage** is turned on for it. It is off by default.
- The switch is in the project's settings on the person's own `ov`, with a warning that advises against local copies: they are not backed up, not shared and not visible on the board.
- A local project needs no sign-in, and nothing about it is ever sent to the board, including by import, upload or snapshot.
- A board project never falls back to files: logged out or offline, commands that read or change it fail with the reason.
- One `ov` can hold both kinds at once. Today `ov login` switches the whole CLI to the server, so the choice has to move to each project.
- Existing local projects are never stranded: the first run after the upgrade says how to turn local storage on or move the project to the board.
- `ov logout` does not fall back to old files for board projects. `ov db import` stays as the one-time way in, and export as the way out.
- Local caches and run state are allowed, never a copy treated as the truth.
- **Attachments** are uploaded to the board and downloaded into a cache when a run needs them. They are stored as files on the server, not in the database, and copied to Backblaze B2, since Litestream covers only the database.
- Attachments follow project access, have a per-file size limit and count towards the per-person limit of SPEC-006. They are served as downloads, never rendered as pages.

## Order
1. Attachment upload, download and backup on the server.
2. One-time upload of existing attachments, checked by count and hash before any local copy is removed.
3. A real ticket run end to end against the board, and a restore drill that includes attachments.
4. Only then make board storage the default.

## Acceptance
- A file attached on one PC is visible on the board and reaches a Worker on another.
- Logged out or offline, no ticket or attachment file of a board project is created or changed.
- A person who never signs in can turn on local storage and use every local feature.
- After an import with one local project, the board holds nothing from it.
- Another user cannot list or download a project's attachments.
- Attachments survive a restore onto a new server.
- Tests still run without a real server.
