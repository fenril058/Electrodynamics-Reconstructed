{
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";

  outputs = { nixpkgs, ... }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "aarch64-darwin" ];
    in {
      devShells = nixpkgs.lib.genAttrs systems (system:
        let
          pkgs = nixpkgs.legacyPackages.${system};
          tex = pkgs.texliveSmall.withPackages (ps: with ps; [
            collection-langjapanese collection-luatex latexmk biblatex biber csquotes
          ]);
        in {
          verification = pkgs.mkShellNoCC {
            packages = [ (pkgs.python3.withPackages (ps: [ ps.sympy ])) ];
          };
          default = pkgs.mkShellNoCC {
            packages = [ tex pkgs.just pkgs.poppler-utils pkgs.gnugrep ];
          };
        });
    };
}
