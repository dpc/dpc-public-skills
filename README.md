# dpc-public-skills

Public agent skills from `~/.agents/skills`.

Build the skill directory with:

```sh
nix build .#skills
```

`.#default` and `.#skills` both produce a directory with skills installed under `share/agents/skills`.

Install these skills into the current project with:

```sh
nix run .#install
```

This creates `./.agents/skills/dpc-public-skills` as a symlink to the packaged skills and adds it to the local Git exclude file.
