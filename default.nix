{ pkgs ? import
    (fetchTarball {
      # nixup: pin=jpetrucciani/nix;
      name = "jpetrucciani-2026-12-01";
      url = "https://github.com/jpetrucciani/nix/archive/e593698619d35cf8470be272120db942c8d5376d.tar.gz";
      sha256 = "1k2prv4q056ydv9p3224fvimfp4js82pmd2hf1p7f0j2143fng1s";
    })
    { }
}:
let
  name = "advent-of-code-2026";

  tools = with pkgs; {
    cli = [
      jfmt
      nixup
    ];
    python = [
      ruff
      (python3.withPackages (p: with p; [
        black
      ]))
    ];
    scripts = pkgs.lib.attrsets.attrValues scripts;
  };

  scripts = with pkgs; { };
  paths = pkgs.lib.flatten [ (builtins.attrValues tools) ];
  env = pkgs.buildEnv {
    inherit name paths; buildInputs = paths;
  };
in
(env.overrideAttrs (_: {
  inherit name;
  NIXUP = "0.0.10";
})) // { inherit scripts; }
