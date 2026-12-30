{ pkgs }: {
  deps = [
    pkgs.python311Full
    pkgs.ffmpeg
    pkgs.libffi
    pkgs.openssl
    pkgs.curl
  ];
}
