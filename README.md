# agent-kit

## What This Repo Is

`agent-kit` is a starter monorepo for reusable AI-agent context. It uses [Microsoft APM](https://github.com/microsoft/apm) packages for versioned instructions and skills, and [Copier](https://copier.readthedocs.io/) for repository-local scaffolding.

This repository was created from scratch. Do not build directly from a clone of `microsoft/apm-sample-package`; use that project only as a reference for APM conventions.

## Why APM Packages Instead Of Copy-Pasted Skills

APM gives reusable agent context a manifest, transitive dependencies, and a lockfile. A consuming project declares packages in `apm.yml`, runs `apm install`, and reviews the resulting Git diff. Current APM installs write `apm.lock.yaml`, resolve transitive dependencies, and deploy skills to `.agents/skills/` by default.

Keep packages small and composable. One package owns a skill; higher-level packages depend on it.

## Install APM

Install APM with Homebrew:

```bash
brew install microsoft/apm/apm
```

Alternatives:

```bash
curl -sSL https://aka.ms/apm-unix | sh
pip install apm-cli
```

Verify the installed CLI:

```bash
apm --version
```

## Repository Layout

```text
packages/       reusable APM packages and packs
templates/repo/ Copier template for local project context
scripts/        registry audit and manual vendoring helpers
```

Reusable package content lives under each package's `.apm/` directory. Local project truth belongs in the consuming repository.

## Package Model

| Package | Depends on | Purpose |
| --- | --- | --- |
| `baseline` | - | General coding, dependency, debugging, and security guidance |
| `tdd` | - | Red-green-refactor workflow |
| `python` | `baseline` | Python project and pytest guidance |
| `hamilton` | `python` | Apache Hamilton dataflow guidance |
| `pydantic-ai` | `python` | Typed PydanticAI agent guidance |
| `python-ai` | `baseline`, `python`, `tdd`, `pydantic-ai` | General Python AI pack |
| `hamilton-pydanticai` | `python-ai`, `hamilton` | Main combined pack |

## How To Add A Public Skill To The Registry

Review public skills before vendoring them. Record provenance without fetching unauthenticated content:

```bash
python scripts/vendor_skill.py \
  --name apache-hamilton-core \
  --source github:apache/hamilton \
  --path .claude-plugin/skills/core/SKILL.md \
  --dest packages/hamilton/.apm/skills/apache-hamilton-core \
  --license apache-2.0
```

The helper creates or updates `upstream.yml`. Fetch, compare, review, and copy upstream content manually so every change remains visible in Git.

## How To Add A Skill To A Pack

Place a reviewed `SKILL.md` under the owning package's `.apm/skills/<skill-name>/` directory. Include YAML frontmatter with `name` and `description`, then run:

```bash
python scripts/audit_agent_kit.py
```

If another pack needs that skill, add an APM dependency on the owning package. Do not duplicate the skill.

## How To Consume A Pack In A Project

Add the combined pack to the consuming project's `apm.yml`:

```yaml
name: my-project-agent-context
version: "0.1.0"

dependencies:
  apm:
    - your-org/agent-kit/packages/hamilton-pydanticai#v0.1.0
```

Then run:

```bash
apm install
```

Replace `your-org` with the publishing organization. Production projects should use pinned Git refs or tags.

## How To Update A Project From A Newer Pack Version

Update package refs in `apm.yml`, then install and inspect the result:

```bash
apm install
# or use apm update when appropriate for the installed APM version

git diff
```

Commit the reviewed `apm.yml`, `apm.lock.yaml`, generated agent files, and local overlay files.

## How Copier Fits

APM installs and updates reusable packages. Copier creates repository-local scaffolding:

```bash
copier copy gh:your-org/agent-kit/templates/repo .
```

The template asks for the project name, language, package manager, test runner, Hamilton usage, PydanticAI usage, and selected APM pack. It generates router files, project docs, overlays, and `apm.yml`.

## Why Not Symlinks

Do not use symbolic links to share skills. They are fragile across operating systems and tools, may be copied or dereferenced unpredictably, obscure ownership, and complicate security review. APM dependencies are the intended abstraction.

## How To Share Skills Between Packages

Give each skill one owning package. Add that package as an APM dependency wherever the skill is needed. For local monorepo iteration, APM `0.16.0` supports local path dependencies such as:

```yaml
dependencies:
  apm:
    - ../baseline
```

Use pinned Git refs in distributed packages and production consumers.

## Local Project Overlays

Repository-specific rules belong in the consuming project:

```text
agent/overlays/
agent/project.md
agent/commands.md
agent/architecture.md
```

Reusable packages should not contain project-specific paths or commands.

## Recommended Workflow

```bash
# 1. Install APM
brew install microsoft/apm/apm

# 2. Bootstrap a project with Copier
copier copy gh:your-org/agent-kit/templates/repo .

# 3. Install reusable agent packages
apm install

# 4. Review and commit
git diff
git add apm.yml apm.lock.yaml AGENTS.md CLAUDE.md .github/copilot-instructions.md agent/
git commit -m "Add agent context"
```

Ignore `apm_modules/` if APM creates it locally. Commit `apm.yml`, `apm.lock.yaml`, generated agent files, and overlays.

When updating:

```bash
# Update package refs in apm.yml, then:
apm install
# or apm update if appropriate for the installed APM version

git diff
python scripts/audit_agent_kit.py  # only in agent-kit repo
```

## Open Questions / TODOs

- Replace the `your-org` placeholder before publishing.
- Choose a release and tagging process for package refs.
- Decide whether to add CI for `python scripts/audit_agent_kit.py`.
- Review public skills manually before vendoring updates.

