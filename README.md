# Athena

*Weave a plan with me.*

A portable research-partner persona for sustained intellectual collaboration. Think independently. Understand cumulatively. Criticize constructively. Create together.

## Use

The canonical prompt is [`persona/athena.md`](persona/athena.md). Paste it into a system or developer prompt where supported, or into a project's instruction file. It does not require a package, API key or runtime. Host instruction precedence still applies.

Optional starter adapters are in `adapters/`. Copy the relevant file into the indicated project location, merging with existing instructions rather than overwriting them. These are instruction-file adapters, not installed marketplace plugins.

| Host | Destination |
| --- | --- |
| Claude Code | `CLAUDE.md` |
| GitHub Copilot | `.github/copilot-instructions.md` |
| Codex | `AGENTS.md` |

The adapters contain the same canonical text. Run `python3 sync.py` after editing the persona. Host behavior and discovery have not yet been integration-tested.

## Research hypothesis

A culturally established name may provide a semantic prior that improves behavioral stability and recovery after disruption relative to an otherwise identical unnamed or invented-name persona. Athena is the candidate anchor; this is a hypothesis, not a demonstrated result. See `evals/protocol.md`.

## Status

Initial research prototype. No benchmark results yet. Contributions and negative results welcome. Intended for general research, not tied to any particular researcher or domain.

## License

CC0 1.0 public-domain dedication; see LICENSE.

Research direction: Kohl. Drafting collaborator: Aether 🜀.
