{
  description = "FastAPI Smart Plug Development Environment";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
    in {
      devShells.${system}.default = pkgs.mkShell {
        packages = with pkgs; [
          python312
          python312Packages.pip
          python312Packages.discordpy
          python312Packages.fastapi
          python312Packages.uvicorn
          python312Packages.python-dotenv
          python312Packages.pydantic
          python312Packages.pytest
          python312Packages.apscheduler
        ];
      };
    };
}