# cadquery-skill

A Claude Code skill for designing 3D-printable parts with CadQuery and CQ-editor on macOS:
toolchain setup, part conventions, geometry checks and git strategy.

- `SKILL.md`: the skill
- `templates/`: `environment.yml`, a starter `part.py` and a `gitignore`

## Install

Link this folder into your personal skills, from inside the repo:

```bash
mkdir -p ~/.claude/skills && ln -s "$PWD" ~/.claude/skills/cadquery
```

Then start a new Claude Code session.

## License

[MIT](LICENSE)
