#!/usr/bin/env python3
"""Crea en dist/ los ZIP de las dos skills, solo con lo que está en git.

segundo-cerebro.zip se sube a la app de Claude o ChatGPT; graphify.zip es para Claude Code y otras IAs del ordenador.
"""
import pathlib, re, subprocess, zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
desc = re.search(r"^description: (.*)$", (RAIZ / "segundo-cerebro/SKILL.md").read_text(encoding="utf-8"), re.M).group(1)
assert len(desc) <= 200, f"La descripción tiene {len(desc)} caracteres (máximo 200)"
(RAIZ / "dist").mkdir(exist_ok=True)
for skill in ("segundo-cerebro", "graphify"):
    lista = subprocess.run(["git", "ls-files", "-z", skill], cwd=RAIZ, check=True, capture_output=True, text=True).stdout.split("\0")
    lista = sorted(a for a in lista if a)
    assert f"{skill}/SKILL.md" in lista, f"{skill}/SKILL.md no está en git"
    with zipfile.ZipFile(RAIZ / "dist" / f"{skill}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for a in lista:
            z.write(RAIZ / a, a)
    print(f"dist/{skill}.zip: {len(lista)} archivos")
