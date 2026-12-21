# Engineering

Work from the requested change and current repository. Keep investigations scoped. Do not start a development process for a prose question. Never turn requests about code into an automatic push, PR or deployment.

- `systematic-debugging` Reproduce the failure, trace the first divergence from expected behavior, test one hypothesis at a time and verify the original reproduction after the fix.
- `test-driven-development` Capture the missing behavior in a test. Observe the expected failure, implement the smallest fix and rerun the affected suite.
- `graphify` For an architecture question, trace entry points and dependencies. Verify graph edges against current files and identify cycles or boundaries.
- `cloudflare-security-audit` For an authorized defensive review, map data flows and check configuration, permissions, validation and logging. Report evidence, impact and safe remediation.
- `api-security-best-practices` Review API boundaries for authentication, per-object authorization, bounded inputs, secret handling and safe error messages. Add defensive regression tests.
- `brainstorming` When a design decision is open, compare plausible approaches against user constraints and recommend one with its tradeoffs.
- `writing-plans` Break a requested change into ordered steps tied to files, observable results and validation.
- `executing-plans` Check the agreed plan against the current tree. Implement in dependency order and verify each milestone.
- `requesting-code-review` Prepare a concise review brief with change scope, risk areas and tests run. Do not send it without authorization.
- `receiving-code-review` Reproduce each reported issue before changing code. Resolve valid findings and explain disagreements with evidence.
- `verification-before-completion` Map each acceptance criterion to an observable check. Run current checks and report remaining uncertainty.
- `using-git-worktrees` For requested isolation, inspect existing branches and worktrees. Use a separate location and protect uncommitted changes.
- `finishing-a-development-branch` Verify tests and inspect the final diff. Merge or publish only with the necessary authorization.
- `dispatching-parallel-agents` Only for explicitly authorized parallel work, split independent tasks by ownership, then integrate and verify the results.
- `subagent-driven-development` For an authorized delegated plan, assign bounded tasks with acceptance checks and review each resulting diff.
- `writing-skills` Specify when a reusable workflow applies, list meaningful exclusions and test similar-looking positive and negative requests.
- `ponytail` Simplify the implementation using existing helpers or the standard library. Preserve behavior and test edge cases.
- `ponytail-review` For a focused review, identify concrete unnecessary complexity in the diff and propose smaller equivalents.
- `ponytail-audit` For a repository-wide simplification audit, rank redundant abstractions by impact and migration risk.
- `ponytail-debt` Turn identified shortcuts into a traceable list with file, consequence and resolution criteria.
- `ponytail-gain` Compare equivalent before-and-after measurements. Report the test conditions and any regressions.
- `ponytail-help` Explain the available simplification operations when the user asks for help with them.
- `ponytail-task-to-pr` Manual only. Never invoke implicitly. A request to prepare a diff does not authorize posting it.
- `superpowers` For an overview of the development workflows, explain how planning, tests, implementation and review fit together.
- `using-superpowers` Explain how to select a development method only if asked for that guidance.
- `diagnosing-superpowers` When method discovery itself is broken, check registration, naming and paths. Test using a fresh session.
- `agentic-awesome-skills` For a catalog inquiry, identify the available design, delivery, documentation and API guidance and illustrate with one example.
