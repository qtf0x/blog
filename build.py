#!/usr/bin/env python3

import subprocess        # for running pandoc
import shutil            # for file operations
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
    shutil.rmtree(output_path, ignore_errors=True)
output_path.mkdir()

mathjax_link = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"
syntax_style = "monochrome"

styles_path = Path("styles/styles.css")
assert styles_path.exists(), "Could not find stylesheet!"

head_frag_path = Path("fragments/header.html")
assert head_frag_path.exists(), "Header fragment not found!"
foot_frag_path = Path("fragments/footer.html")
assert foot_frag_path.exists(), "Footer fragment not found!"
meta_frag_path = Path("fragments/meta.html")
assert meta_frag_path.exists(), "Meta fragment not found!"
# -----------------------------------------------------------------------------

for md_file in Path(content_path).rglob("*.adoc"):
    html_file = output_path.joinpath(f'{Path(md_file.name).stem}.html')
    print(f'Processing {html_file}')

    proc = subprocess.run([pandoc_bin, '--highlight-style', syntax_style, f'--mathjax="{mathjax_link}"', '-c', styles_path, '-B', head_frag_path, '-A', foot_frag_path, '-H', meta_frag_path, '-s', f'{str(md_file)}', '-o', html_file], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(proc.stdout.decode('utf-8'))

print("Copying assets...")
for directory in [Path("scripts"), Path("images"), Path("styles")]:
    shutil.copytree(directory, output_path.joinpath(directory))

