# One checkpoint per task

Use .custom-dev/tasks/ID.md relative to this project. Respect current permissions and the record aid. IDs are independent of agents. Use ACTIVE, BLOCKED, DONE or ARCHIVED. Update only at a meaningful slice, milestone, approved decision, blocker, transfer, explicit checkpoint or completion. Never assume exit hooks or write per reply.

- Record goal, scope, approved source IDs, constraints and decisions. Separate done from pending. List changes by path and symbol, worktree label, baseline commit if known, dirty tracked paths and untracked work to protect.
- Record checks with working directory, command, outcome, revision and relevant inputs. Include outstanding checks, risks, blockers and next safe action. Name any unverified inputs. Never persist prior permissions as grants.
- Send only the task ID, project-relative record path, baseline and gaps to the next agent. Separate worktrees need an explicit sanitized transfer. For a read-only request return a draft. Never auto-commit.
