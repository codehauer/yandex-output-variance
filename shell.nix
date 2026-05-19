{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell rec {
  buildInputs = [
    pkgs.firefox
    pkgs.xclip
    pkgs.python312Packages.numpy
    pkgs.python312Packages.pandas
    pkgs.python312Packages.transformers
    pkgs.python312Packages.sentencepiece
    pkgs.python312Packages.retry
  ];

  # Optionally, you can also set any environment variables or custom configurations here
  shellHook = ''
    echo "Welcome to the Nix shell environment with Firefox and xclip!"
  '';
}
