{
  description = "simple python flake for uv";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-26.11";
  };

  outputs =
    {
      nixpkgs,
      ...
    }:
    let
      inherit (nixpkgs) lib;
      forAllSystems = lib.genAttrs lib.systems.flakeExposed;
    in
    {
      devShells = forAllSystems (
        system:
        let
          pkgs = import nixpkgs {
            inherit system;
          };
        in
        {
          default = pkgs.mkShell {
            packages = with pkgs; [
              python314
              uv
              ruff
              stdenv.cc.cc.lib
              stdenv.cc
              stdenv.cc.cc.lib
              zlib
              pkg-config
              libsForQt5.wrapQtAppsHook
              (python314Packages.matplotlib.override {
                # https://discourse.nixos.org/t/python-matplotlib-cant-show-plot-in-nixos/52562/3
                enableQt = true;
              })
            ];

            env = {
              UV_PYTHON = "${pkgs.python314}/bin/python3";
              UV_PYTHON_DOWNLOADS = "never";
              UV_PYTHON_PREFERENCE = "only-system";
              LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath (
                with pkgs;
                [
                  stdenv.cc.cc.lib
                  zlib
                ]
              );
            };

            shellHook = ''
              uv sync
              echo "run 'uv run fastapi dev' to start backend server"
            '';
          };
        }
      );
    };
}
