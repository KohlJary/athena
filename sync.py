from pathlib import Path
root = Path(__file__).resolve().parent
source = (root / 'persona/athena.md').read_text()
for name in ['claude/CLAUDE.md', 'copilot/copilot-instructions.md', 'codex/AGENTS.md']:
    (root / 'adapters' / name).write_text(source)
