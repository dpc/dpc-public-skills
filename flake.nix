{
  description = "Public agent skills";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";

    flakebox = {
      url = "github:rustshop/flakebox";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };

  outputs =
    {
      self,
      nixpkgs,
      flakebox,
      ...
    }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "x86_64-darwin"
        "aarch64-darwin"
      ];

      forAllSystems = nixpkgs.lib.genAttrs systems;
      mkFlakeboxLib =
        pkgs:
        flakebox.lib.mkLib pkgs {
          config.vale.enable = true;
        };
    in
    {
      packages = forAllSystems (
        system:
        let
          pkgs = import nixpkgs { inherit system; };
        in
        rec {
          skills =
            pkgs.runCommand "dpc-public-skills"
              {
                meta.license = [
                  pkgs.lib.licenses.cc0
                  pkgs.lib.licenses.mit
                ];
              }
              ''
                mkdir -p "$out/share/agents/skills" "$out/share/licenses/dpc-public-skills"
                cp -R ${./skills}/. "$out/share/agents/skills/"
                cp ${./LICENSE} "$out/share/licenses/dpc-public-skills/LICENSE"
              '';

          install = pkgs.writeShellApplication {
            name = "install-dpc-public-skills";
            meta.license = pkgs.lib.licenses.cc0;
            runtimeInputs = [
              pkgs.coreutils
              pkgs.git
              pkgs.gnugrep
            ];
            text = ''
              project_root="$PWD"
              exclude_file=""
              if git_root="$(git rev-parse --show-toplevel 2>/dev/null)"; then
                project_root="$git_root"
                exclude_file="$(git rev-parse --git-path info/exclude)"
              else
                echo "warning: not in a Git repository; skipped git exclude" >&2
              fi

              target="$project_root/.agents/skills/dpc-public-skills"
              source="${skills}/share/agents/skills"

              mkdir -p "$(dirname "$target")"

              if [ -e "$target" ] && [ ! -L "$target" ]; then
                echo "error: $target exists and is not a symlink" >&2
                exit 1
              fi

              ln -sfn "$source" "$target"

              if [ -n "$exclude_file" ]; then
                mkdir -p "$(dirname "$exclude_file")"
                touch "$exclude_file"
                pattern="/.agents/skills/dpc-public-skills"
                if ! grep -Fxq "$pattern" "$exclude_file"; then
                  printf '\n%s\n' "$pattern" >> "$exclude_file"
                fi
              fi
            '';
          };

          default = skills;
        }
      );

      devShells = forAllSystems (
        system:
        let
          pkgs = import nixpkgs { inherit system; };
          flakeboxLib = mkFlakeboxLib pkgs;
        in
        # This documentation-only project has no Cargo workspace, so use
        # Flakebox's Vale package without constructing its Rust tooling.
        {
          default = pkgs.mkShell {
            packages = [ flakeboxLib.config.vale.package ];
          };
        }
      );

      checks = forAllSystems (
        system:
        let
          pkgs = import nixpkgs { inherit system; };
          flakeboxLib = mkFlakeboxLib pkgs;
        in
        {
          vale =
            pkgs.runCommand "vale-check"
              {
                nativeBuildInputs = [ flakeboxLib.config.vale.package ];
                src = self;
              }
              ''
                cp -r "$src" work
                chmod -R u+w work
                cd work
                find . -type f -name '*.md' -print0 |
                  xargs -0 -r vale --config .vale.ini --
                touch "$out"
              '';
        }
      );
    };
}
