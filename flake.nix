{
  description = "Public agent skills";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs =
    { nixpkgs, ... }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "x86_64-darwin"
        "aarch64-darwin"
      ];

      forAllSystems = nixpkgs.lib.genAttrs systems;
    in
    {
      packages = forAllSystems (
        system:
        let
          pkgs = import nixpkgs { inherit system; };
        in
        rec {
          skills = pkgs.runCommand "dpc-public-skills" { } ''
            mkdir -p "$out/share/agents/skills"
            cp -R ${./skills}/. "$out/share/agents/skills/"
          '';

          default = skills;
        }
      );
    };
}
