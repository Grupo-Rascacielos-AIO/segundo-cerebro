#!/usr/bin/env python3
"""Crea dist/segundo-cerebro.zip, el archivo que se sube a la app de Claude (Skills → Subir una skill).

Mete solo lo que está en git dentro de segundo-cerebro/, con la carpeta segundo-cerebro/ en la raíz del ZIP,
y comprueba que la descripción de SKILL.md cumple el límite de 200 caracteres de la app.
"""
import pathlib, re, subprocess, zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
skill = (RAIZ / "segundo-cerebro" / "SKILL.md").read_text(encoding="utf-8")
desc = re.search(r"^description: (.*)$", skill, re.M).group(1)
assert len(desc) <= 200, f"La descripción tiene {len(desc)} caracteres (máximo 200)"
assert re.search(r"^name: segundo-cerebro$", skill, re.M), "SKILL.md tiene que empezar con name: segundo-cerebro"

archivos = subprocess.run(["git", "ls-files", "segundo-cerebro"], cwd=RAIZ, check=True,
                          capture_output=True, text=True).stdout.split()
assert "segundo-cerebro/SKILL.md" in archivos, "segundo-cerebro/SKILL.md no está en git"
(RAIZ / "dist").mkdir(exist_ok=True)
zip_ = RAIZ / "dist" / "segundo-cerebro.zip"
with zipfile.ZipFile(zip_, "w", zipfile.ZIP_DEFLATED) as z:
    for a in sorted(archivos):
        z.write(RAIZ / a, a)
print(f"{zip_.relative_to(RAIZ)}: {len(archivos)} archivos, {zip_.stat().st_size // 1024} KB")
