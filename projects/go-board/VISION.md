ov is a local tool that plans, dispatches and reviews AI-built work on code projects. All management state is plain files in git, in a workspace folder separate from the projects. It is one Go binary using only the standard library, with a React + TypeScript web UI embedded in it, and it works on Windows, macOS and Linux.

An Overseer agent turns accepted specs into small tickets. Worker agents build one ticket each in their own git worktree. A fresh Reviewer agent decides what merges. The human answers questions, accepts specs and reviews the result.

ov is also used to develop itself, and the same checkout is where its author works. Priorities, in order:
1. Never lose or overwrite the author's work: landing a ticket must not revert commits or touch uncommitted edits.
2. Small, simple files. ov scores its own code health and rejects touched files that get worse.
3. Every behaviour change has a test. Tests never touch the real ov workspace.
4. Stay dependency-free and cross-platform.
5. Make ov cheaper and faster to use across all the author's other projects, since improving ov exists to speed up work on them.

Not goals: hosted or multi-user features, or anything that needs a server beyond the local `ov serve`.