#!/usr/bin/env python3
"""Gera o ZIP de entrega sem incluir ambientes virtuais ou caches."""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "entrega_shor_fakeaachen.zip"

REQUIRED_FILES = (
    "relatorio.pdf",
    "shor_original.py",
    "shor_otimizado.py",
    "resultados.csv",
    "requirements.txt",
    "README.md",
)

EXCLUDED_PARTS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", "__MACOSX"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".zip"}


def main() -> int:
    missing = [name for name in REQUIRED_FILES if not (ROOT / name).is_file()]
    if missing:
        print("Arquivos obrigatórios ausentes:", ", ".join(missing), file=sys.stderr)
        return 1

    pdf = ROOT / "relatorio.pdf"
    if pdf.stat().st_size < 10_000:
        print("relatorio.pdf parece incompleto ou é apenas um arquivo vazio.", file=sys.stderr)
        return 1

    files = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path == OUTPUT or path.name == ".DS_Store":
            continue
        relative = path.relative_to(ROOT)
        if any(part in EXCLUDED_PARTS for part in relative.parts):
            continue
        if path.suffix in EXCLUDED_SUFFIXES:
            continue
        files.append((path, relative))

    with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for path, relative in sorted(files, key=lambda item: str(item[1]).lower()):
            archive.write(path, relative.as_posix())

    with zipfile.ZipFile(OUTPUT, "r") as archive:
        corrupt = archive.testzip()
        names = set(archive.namelist())
    if corrupt is not None:
        OUTPUT.unlink(missing_ok=True)
        print(f"Falha de integridade no ZIP: {corrupt}", file=sys.stderr)
        return 1
    missing_in_zip = [name for name in REQUIRED_FILES if name not in names]
    if missing_in_zip:
        OUTPUT.unlink(missing_ok=True)
        print("Arquivos obrigatórios ausentes no ZIP:", ", ".join(missing_in_zip), file=sys.stderr)
        return 1

    print(f"ZIP criado e verificado: {OUTPUT.name}")
    print(f"Arquivos incluídos: {len(files)}")
    print(f"Tamanho: {OUTPUT.stat().st_size:,} bytes")
    print("Obrigatórios conferidos:", ", ".join(REQUIRED_FILES))
    print("Atenção: confirme que relatorio.pdf foi regenerado a partir do relatorio.md atualizado.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
