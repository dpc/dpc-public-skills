# dpc-public-skills

Public agent skills from `~/.agents/skills`.

## Build

Build the skill directory with:

```sh
nix build .#skills
```

`.#default` and `.#skills` both produce a package with skills under `share/agents/skills` and the CC0 legal code at `share/licenses/dpc-public-skills/LICENSE`.

The MIT notice for the Stop Slop adaptation is included at
`share/agents/skills/multipart-review-prose/LICENSE`, alongside its provenance
notes and reference files.


## Install / use

Install these skills into the current project with:

```sh
nix run .#install
```

This creates `./.agents/skills/dpc-public-skills` as a symlink to the packaged skills and adds `/.agents/skills/dpc-public-skills` to the local Git exclude file.

To use these skills from another flake, add this flake as an input and run the installer from your dev shell:

```nix
inputs.dpc-public-skills = {
  url = "git+https://radicle.dpc.pw/z2HR882B4c4mTdAgdt4SozpdeTuMf.git";
  inputs.nixpkgs.follows = "nixpkgs";
};
```

Then include it in `outputs` and call the installer for the current system from your dev shell. For example, with flakebox shells:

```nix
outputs =
  { flake-utils, dpc-public-skills, ... }@inputs:
  flake-utils.lib.eachDefaultSystem (
    system:
    let
      # define pkgs and flakeboxLib here
    in
    {
      devShells = flakeboxLib.mkShells {
        shellHook = ''
          ${dpc-public-skills.packages.${system}.install}/bin/install-dpc-public-skills
        '';
      };
    }
  );
```

The same command can be used from any other dev-shell `shellHook`.
