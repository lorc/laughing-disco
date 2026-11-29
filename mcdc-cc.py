#!/usr/bin/env python3

import os
import subprocess
import sys


CFLAGS = ["-Wno-error=unused-value",
          "-Wno-error=parentheses-equality",
          "-Wno-error=misleading-indentation",
          "-Wno-unused-command-line-argument"]


def main():
    cc = sys.argv[1]
    args = sys.argv[2:]

    if "-c" not in args or "-o" not in args:
        os.execvp(cc, [cc] + args)

    src = [a for a in args if a.endswith(".c")]

    if len(src) != 1:
        os.execvp(cc, [cc] + args)

    obj = args[args.index("-o") + 1]
    i_file = os.path.splitext(obj)[0] + ".i"

    preproc_args = ["-E" if a =="-c" else a for a in args]
    preproc_args[preproc_args.index("-o") + 1] = i_file
    subprocess.run([cc] + preproc_args, check=True)

    comp = [i_file if a == src[0] else a for a in args]
    os.execvp(cc, [cc] + comp + CFLAGS)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        sys.exit(e.returncode)