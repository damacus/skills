# Skills

[![skills.sh](https://skills.sh/b/damacus/skills)](https://skills.sh/damacus/skills)

Agent skills curated for my own workflows.

This repository is the source of truth for maintained skills. Edit and validate
them here, then refresh their global installations. Project repositories keep
project facts and references to skills; they must not carry competing copies.
Bundled plugin skills remain owned by their plugin distribution.

For migrations, use `migrate` to establish the reference, `grilling` to resolve
important decisions, and `slice` to define complete journeys. Use `team-planning`
only when coordination is needed, then `team-slice-development` for execution.
`adaptive-model-routing` owns all model choices. The former
`team-tranche-development` and installed `team-development` names are retired.

## Install

Install the full collection:

```sh
npx skills@latest add damacus/skills
```

Install a single skill:

```sh
npx skills@latest add damacus/skills --skill <skill-name>
```

Install the Ruby router globally into the shared agent skill directory:

```sh
npx skills@latest add damacus/skills --skill ruby --global
```

## Available Skills

Skills are organized by category under `skills/`.

### Agent Team

- **[team-planning](./skills/agent-team/team-planning/SKILL.md)**
- **[team-slice-development](./skills/agent-team/team-slice-development/SKILL.md)**

### Engineering

- **[cli-design](./skills/engineering/cli-design/SKILL.md)**
- **[go-optimizer](./skills/engineering/go-optimizer/SKILL.md)**
- **[structure-codebase](./skills/engineering/structure-codebase/SKILL.md)**

### Language

- **[fish-shell](./skills/language/fish-shell/SKILL.md)**
- **[medtracker-rust](./skills/language/medtracker-rust/SKILL.md)** — MedTracker-specific
  Rust migration guidance, installed globally and scoped to that project.
- **[ruby](./skills/language/ruby/SKILL.md)** — Ruby and Rails router covering
  RSpec, Minitest, Cucumber, quality, coverage, databases, and tooling.

The `ruby` skill replaces the former standalone Rails, RSpec, SimpleCov,
RuboCop, RubyCritic, Ruby LSP, design-review, and PostgreSQL analyzer entry
points. Install and invoke `ruby`; it conditionally loads only the guidance the
detected project and task require.

### Operations

- **[accounting-sync](./skills/operations/accounting-sync/SKILL.md)**
- **[alert-investigator](./skills/operations/alert-investigator/SKILL.md)**
- **[chef-custom-resources](./skills/operations/chef-custom-resources/SKILL.md)**
- **[failing-deployments](./skills/operations/failing-deployments/SKILL.md)**
- **[modernize](./skills/operations/modernize/SKILL.md)**

### Productivity

- **[plain-technical-writing](./skills/productivity/plain-technical-writing/SKILL.md)**
- **[progress-report](./skills/productivity/progress-report/SKILL.md)** — Compact
  HTML reports from authoritative JSON, with snapshot times and checklists.
- **[storyboard](./skills/productivity/storyboard/SKILL.md)**
- **[translate](./skills/productivity/translate/SKILL.md)**

### Security

- **[security-maintenance](./skills/security/security-maintenance/SKILL.md)**

### TUI

- **[tui-demo](./skills/tui/tui-demo/SKILL.md)** — Record repeatable terminal demos and export GIFs for GitHub.
- **[tui-expert](./skills/tui/tui-expert/SKILL.md)**

### UI

- **[ui-professional](./skills/ui/ui-professional/SKILL.md)**
- **[wear-os-design](./skills/ui/wear-os-design/SKILL.md)** — Native watch layouts,
  navigation, touch feedback and physical-device verification.

### Workflow

- **[adaptive-model-routing](./skills/workflow/adaptive-model-routing/SKILL.md)**
- **[gh-address-comments](./skills/workflow/gh-address-comments/SKILL.md)**
- **[grilling](./skills/workflow/grilling/SKILL.md)**
- **[migrate](./skills/workflow/migrate/SKILL.md)**
- **[openspec-apply-change](./skills/workflow/openspec-apply-change/SKILL.md)**
- **[openspec-archive-change](./skills/workflow/openspec-archive-change/SKILL.md)**
- **[openspec-explore](./skills/workflow/openspec-explore/SKILL.md)**
- **[openspec-propose](./skills/workflow/openspec-propose/SKILL.md)**
- **[openspec-sync-specs](./skills/workflow/openspec-sync-specs/SKILL.md)**
- **[openspec-update-change](./skills/workflow/openspec-update-change/SKILL.md)**
- **[pr](./skills/workflow/pr/SKILL.md)**
  Writes PR bodies and publishes GitHub PRs. Replaces `github-pr`.
- **[retro](./skills/workflow/retro/SKILL.md)**
- **[screenshot-github](./skills/workflow/screenshot-github/SKILL.md)**
- **[slice](./skills/workflow/slice/SKILL.md)**
- **[stack-pull-requests](./skills/workflow/stack-pull-requests/SKILL.md)**
- **[start](./skills/workflow/start/SKILL.md)**
- **[wtf](./skills/workflow/wtf/SKILL.md)**

## Layout

- `skills/agent-team/`
- `skills/engineering/`
- `skills/language/`
- `skills/operations/`
- `skills/productivity/`
- `skills/security/`
- `skills/tui/`
- `skills/ui/`
- `skills/workflow/`

## Validation

Run the focused authored-source checks from the repository root:

```sh
task test
```

This validates the Ruby package, all published skill frontmatter, internal
links, the README inventory, router targets, bundled scripts, and Markdown for
the changed Ruby-router documentation. Unrelated legacy Markdown is outside
this focused gate.
