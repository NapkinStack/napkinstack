# NapkinStack

An engineering framework for anyone who has software built by AI coding agents and must keep control
without reading every line: modules, contracts, and guardrails checked in CI or locally. One command
creates the project, which then receives new versions on demand; no application stack is imposed.

You need [uv](https://docs.astral.sh/uv/) and git, on Linux or macOS (on Windows, inside WSL). Paste this
to your coding agent, opened in an empty folder, with your idea at the end:

```text
Build this with nstack (if the command is missing: uv tool install napkinstack --with-executables-from pre-commit).
Before any code, create the project with nstack init; nstack init --help says its options, and --forge none
suits a project with no repository online yet. Then read AGENTS.md in the project's folder and follow it.
Give me a first version I can try, in this session. My idea:
```

Or create the project yourself:

```bash
uv tool install napkinstack --with-executables-from pre-commit
nstack init my-project
```

What it is for, what it is not for, and every command:
[the README](https://github.com/NapkinStack/napkinstack#readme). What each version changes:
[the changelog](https://github.com/NapkinStack/napkinstack/blob/main/CHANGELOG.md). Licence: MIT.
