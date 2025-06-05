#!/usr/bin/env python3

import subprocess        # for running pandoc
import shutil
from pathlib import Path # for OS file paths

# Paths -----------------------------------------------------------------------
pandoc_bin = Path("pandoc")
try:
    shutil.which(pandoc_bin)
except shutil.Error:
    assert False, "Pandoc not found on system PATH!"

content_path = Path("content")
assert content_path.exists(), "No content directory to compile!"

output_path = Path.cwd().joinpath('public')
if output_path.exists():
    output_path.rmdir()
else:
    output_path.mkdir()

mathjax_link = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"
# -----------------------------------------------------------------------------

for md_file in Path(content_path).rglob("*.md"):
    html_file = output_path.joinpath(f'{Path(md_file.name).stem}.html')
    print(f'Processing {html_file}')

    proc = subprocess.run([pandoc_bin, '--toc', f'--mathjax="{mathjax_link}"', '-s', f'{str(md_file)}', '-o', html_file], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(proc.stdout.decode('utf-8'))
