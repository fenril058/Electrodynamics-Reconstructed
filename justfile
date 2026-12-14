set shell := ["bash", "-eu", "-c"]

export TEXMFHOME := justfile_directory() / "build/texmf"
export TEXMFCONFIG := justfile_directory() / "build/texmf-config"

all: (build "1") (build "2") (build "3")

build n="1" *options:
    [[ "{{n}}" =~ ^[123]$ ]]
    latexmk -norc -r .latexmkrc -outdir=build/volume{{n}} -jobname=volume{{n}} {{options}} tex/volume{{n}}/main.tex

watch n="1":
    just build {{n}} -pvc -view=none

check: (verify "1") (verify "2") (verify "3")

verify n: (build n)
    #!/usr/bin/env bash
    set -eu
    base=build/volume{{n}}/volume{{n}}
    LC_ALL=C pdfinfo "$base.pdf" | grep -E '^Pages: +[1-9]'
    test -s "$base.bbl"
    if grep -E '^LaTeX Warning: .*undefined|Rerun to get cross-references right|multiply defined|Missing character:|Please \(re\)run Biber|> (WARN|ERROR) - ' "$base.log" "$base.blg"; then
        exit 1
    else
        test $? -eq 1
    fi
    grep -F 'Overfull ' "$base.log" || true

clean:
    rm -rf build/volume1 build/volume2 build/volume3
