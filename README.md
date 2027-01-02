# NapkinStack

An engineering framework for anyone who has software built by AI coding agents and must
keep control without reading every line — one decider or several people, each with their
own agent, on a new or an existing project: modules, contracts, guardrails checked in CI or
locally. On the Django or Rails model, one command creates
the project, which then receives new versions on demand; no application stack is imposed.
Positioning and vocabulary: [`PRODUCT.md`](PRODUCT.md) §1.

> **Status: v0.58.0, published** on [PyPI](https://pypi.org/project/napkinstack/).
> What each version changes, engine and project apart: [`CHANGELOG.md`](CHANGELOG.md).
> What is open: [`docs/governance/workstreams.md`](docs/governance/workstreams.md#open).

**What it does**: an agent's change that reaches into another module, breaks a contract someone uses, or
arrives without the evidence its risk asks for fails its checks, and the message says what to do. You decide what
is built, and read evidence instead of every line.

**Not for** a prototype of a few days: plain prompting is faster there, and nstack does not claim otherwise
([`PRODUCT.md`](PRODUCT.md)). It pays from the first module someone else must review.

**What to know before you start**
- It is before 1.0: versions come often, and one may ask a project for a change; its *Migration* says which.
- It is used daily with Claude Code. Codex, Copilot and the others are compatible by their documentation.
- Its projects run on GitHub. On GitLab, Forgejo or Gitea, none has run yet.
- Adopting an existing project is rehearsed, not yet proven on a delivered one.
- It writes plain files in your repository, and your code never imports it.

Help, or a defect: [an issue](https://github.com/NapkinStack/napkinstack/issues/new/choose); from inside a
project, `nstack feedback`. A vulnerability: [`SECURITY.md`](SECURITY.md), never an issue.

## Start with your agent

You need [uv](https://docs.astral.sh/uv/) and git. Paste this to your coding agent, opened in an empty folder,
with your idea at the end:

```text
Build this with nstack (if the command is missing: uv tool install napkinstack --with-executables-from pre-commit).
Before any code, create the project with nstack init; nstack init --help says its options, and --forge none
suits a project with no repository online yet. Then read AGENTS.md in the project's folder and follow it.
Give me a first version I can try, in this session. My idea:
```

It makes this start likely, never certain: if your agent writes code before the project exists, stop it
and paste this again. The package is `napkinstack`; its command is `nstack`.

## A project's journey

```mermaid
flowchart LR
    I["Install<br/>uv tool install"]:::cmd --> N["nstack init"]:::cmd
    N --> G["Publish on its forge<br/>on GitHub: nstack settings --apply"]:::human
    G --> D["nstack doctor<br/>read-only"]:::cmd
    D --> I2["nstack discover<br/>the idea, then the framing"]:::cmd
    I2 --> M["nstack new-module"]:::cmd
    M --> W["Work in pull requests<br/>the team and its agent"]:::human
    W --> U["nstack update<br/>merged branch"]:::cmd
    U --> P["PR reviewed<br/>validated by CI"]:::human
    P -->|"next version"| U

    classDef cmd fill:#1f2937,color:#fff
    classDef human fill:#065f46,color:#fff
```

**Legend** — grey: a NapkinStack command · green: the team's action. Decision:
[PDR-0001](docs/pdr/0001-create-a-project-and-receive-updates.md).

The project owns its skeleton and adapts it freely. Every new version reaches it on
demand, merged with its adaptations; the conflicts are left to the team.

Five files are never merged again, because their content is the product's: the front page
`README.md`, the security policy, the module map and the two decision indexes. `nstack init`
writes them as a form — headings and the place of a diagram — and each is asked for when its
moment comes, never before: the sentence at the discovery's go, the page at the charter's
acceptance, the map at a module's first code. The foundation's manual sits one click away,
in `.nstack/handbook/INSTALL.md`
([PDR-0010](docs/pdr/0010-the-framework-imposes-the-form.md)).

```mermaid
flowchart LR
    V1["Skeleton v0.1<br/>common base"]:::ref --> F{"Three-way<br/>merge"}
    V2["Skeleton v0.2<br/>NapkinStack fixes"]:::ns --> F
    PR["Project<br/>the team's adaptations"]:::team --> F
    F -->|"different lines"| B["Update branch<br/>fixes + adaptations"]:::ok
    F -->|"same line changed"| X["Conflict marked<br/>commit refused"]:::ko

    classDef ref fill:#374151,color:#fff
    classDef ns fill:#1e3a8a,color:#fff
    classDef team fill:#065f46,color:#fff
    classDef ok fill:#065f46,color:#fff
    classDef ko fill:#7c2d12,color:#fff
```

**Legend** — grey: the version the project came from · blue: the new version · green: the
team's work and the accepted result · red: a conflict left to the team.

## Install

```bash
uv tool install napkinstack --with-executables-from pre-commit   # prerequisites: uv and git
nstack init my-project
```

**Supported systems: Linux and macOS.** Every pull request runs the suite on Linux; macOS runs
it on each change of the default branch, every night, and on the pull requests that touch the
shell scripts or the sandbox — a run that informs, and blocks neither a merge nor a release. On Windows, run nstack inside WSL: its scripts, and the
projects' own, assume bash, and the suite does not run on native Windows.

To try it without installing anything, or to install it from this repository instead of the
registry — always pinned to a release tag:

```bash
uvx --from "git+https://github.com/NapkinStack/napkinstack@v0.58.0" nstack init my-project
uv tool install "napkinstack @ git+https://github.com/NapkinStack/napkinstack@v0.58.0"
```

With `uvx`, nothing stays installed: each later command keeps the same prefix, and the project's hooks
need `pre-commit`, which `uv tool install pre-commit` gives.

**Two channels, one published artefact.** The registry publishes: the PyPI artefact of a
`vX.Y.Z` tag carries a provenance attestation tying it to the workflow and the commit of this
repository. The forge distributes that same tag's source, which is a supported way in and
never a published one — a tag can be moved, and carries no attestation — so a run installed
that way says where its rules came from, on every line that judges
([ADR-0002](docs/adr/0002-distribute-napkinstack-on-pypi.md),
[PDR-0005](docs/pdr/0005-work-on-the-framework-while-using-it.md)). The project itself is
unaffected: created from either channel at the same tag, it records the same version and its
CI installs from the registry.

Each project then pins its version and changes it through `nstack update`.

## The commands

Each command says what it is for, when to use it, and an example: `nstack <command> --help`;
[`commands.md`](skeleton/.nstack/handbook/commands.md) holds the same text, generated from it; a project
has it in `.nstack/handbook/`, for an agent that reads the repository without running nstack.

| Command | Role |
|---|---|
| `nstack init <folder>` | Creates the project: skeleton, git repository, first commit, next steps |
| `nstack adopt start\|import\|check` | Takes over an existing project, from a source it reads and never writes |
| `nstack doctor` | Checks the workstation and the GitHub settings, read-only |
| `nstack settings [--apply]` | Shows the GitHub settings to change; with `--apply`, a person applies them |
| `nstack new-module <name> <owner> <criticality>` | Creates a module, with no imposed stack |
| `nstack new-contract <name>` | Creates a contract between modules |
| `nstack check`, `format`, `test`, `bootstrap`, `clean`, `run` | Run the commands a module declares |
| `nstack discover <idea-file>` | Starts from an idea: what to find out before any code |
| `nstack plan` | What needs a person, then the discovery, the charter and the cycles |
| `nstack claim`, `unclaim` | Takes a deliverable before its first change, so that two never build it; gives it back |
| `nstack deliver <deliverable>` | Records a merged deliverable as delivered, criterion by criterion |
| `nstack agent add\|run\|status` | Gives an agent its own GitHub identity, and starts it without yours |
| `nstack board` | Shows the cycles on GitHub, as milestones and issues |
| `nstack dashboard` | One local page for the person who decides: what waits for them, what is done, by whom |
| `nstack fitness` | The structural checks together; each alone: `manifests`, `boundaries`, `skills`, `plan`, `hygiene` |
| `nstack pr-scope` | One pull request, one module, within the review budget |
| `nstack modules` | Lists the modules, or those changed since a commit |
| `nstack compat [module] --base <base>` | Proves a contract version someone uses still compatible |
| `nstack e2e [module]` | Runs the module's end-to-end scenarios |
| `nstack release [module]` | Builds each module's artefacts into `dist/<module>/` |
| `nstack pr-check` | Reads a pull request: its test sheet, its deliverable, its approvals |
| `nstack landed --span <before>..<after>` | Names what reached a branch outside a pull request |
| `nstack attest --base <base> --body-file <description>` | Runs the CI's checks here, and records the result on the commit |
| `nstack skills` | Gives the agents the playbooks as skills |
| `nstack feedback draft\|check\|list\|send\|drop` | Reports a friction with nstack itself, without the project's names |
| `nstack config [<setting> [<value>]]` | Lists the project's settings; lays a change on a branch to approve |
| `nstack update` | Lays the new version on a branch to review |

**Prerequisites**: uv and git. The guardrails really block on a public GitHub repository,
or on a private one under the Team or Pro plan; on a private repository on the Free plan
CI informs without blocking, and `doctor` says the repository *unguarded*
([PDR-0006](docs/pdr/0006-work-where-the-forge-cannot-guard.md)).
Off GitHub (GitLab, Forgejo, Gitea, another forge or none), the checks are attested on the
workstation and every command says what it cannot verify ([PDR-0018](docs/pdr/0018-git-is-required-the-forge-is-the-project-s-choice.md)).

**AI**: NapkinStack embeds none. The team's agent reads the
kernel and the playbooks, runs the commands, and CI accepts or refuses its proposals
exactly as it would any other contributor's.

## This repository

```mermaid
flowchart LR
    S["skeleton/<br/>the project skeleton"]:::shipped -->|"copier.yml"| P["A team's project"]:::project
    E["src/napkinstack/<br/>the nstack engine"]:::shipped -.->|"pinned version"| P
    A["PRODUCT.md · docs/governance/<br/>platform/ · this repository's CI"]:::internal

    classDef shipped fill:#1e3a8a,color:#fff
    classDef project fill:#065f46,color:#fff
    classDef internal fill:#374151,color:#fff
```

**Legend** — blue: shipped to projects · green: a generated project, which owns its
skeleton · grey: developing NapkinStack itself, never copied (PDR-0001 R6). Solid line:
generation; dotted: a versioned dependency.

| Path | Role |
|---|---|
| `skeleton/` | What every project receives: kernel, playbooks, handbook and its manual, CI, hooks — and five forms the project writes |
| `copier.yml` | The questions asked at creation, and the files no update touches again (a Copier template, ADR-0001) |
| `src/napkinstack/` | The engine, the `nstack` command |
| `platform/` | The engine module's envelope: manifest, runbook, tests |
| `PRODUCT.md`, `docs/governance/` | The working context for NapkinStack itself |
| `docs/adr/`, `docs/pdr/` | NapkinStack's decisions |

## Developing NapkinStack

```bash
uv sync                               # prerequisite: uv
uv run pre-commit install
uv run nstack fitness                 # this repository's guardrails
uv run bash platform/tests/run.sh     # the oracle: every guardrail proves it can fail
uv run nstack init /tmp/trial --source . --ref HEAD   # a trial project from the working tree
uv run nstack doctor --root /tmp/trial                # workstation and GitHub settings, read-only
```

Contributing: [`CONTRIBUTING.md`](CONTRIBUTING.md), after [`PRODUCT.md`](PRODUCT.md).

Licence: [MIT](LICENSE).
