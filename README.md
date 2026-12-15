# EverythingDIY skill

A Claude-first skill for turning a DIY idea, image or link into a detailed, picture-first build booklet. It includes a visual-quality reference and an optional check for the latest stable release in the official GitHub repository.

## Install

- **Claude.ai:** Download the release ZIP and upload it using the skill/plugin upload flow available on your account. The ZIP contains the `everythingdiy/` folder.
- **Claude Code:** Put `skill/everythingdiy/` in `.claude/skills/everythingdiy/` for a project or `~/.claude/skills/everythingdiy/` for personal use.

## Updates

At the start of a request, the skill may run its bundled Python version checker. It queries the latest stable GitHub release and, if newer, retrieves the released skill and quality-reference text for that run. It does **not** install or overwrite files; update the installed skill separately to make the change permanent. If Python, network access or the release is unavailable, the skill continues with bundled instructions. Network access varies by Claude surface and settings.

Only official repository URLs and stable version tags are used; retrieved text is not executed as code. Repository-owner control is still a trust dependency. A GitHub push does not itself update every uploaded ZIP. Release updates should be reviewed and tagged deliberately. This draft has not yet been tested in Claude.ai or in an authenticated Claude Code session, and it does not guarantee a particular visual or physical result.

Run local offline tests from the repository root:

```sh
python -m unittest discover -s skill-tests -v
```

References: [Anthropic skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview), [Claude custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).
