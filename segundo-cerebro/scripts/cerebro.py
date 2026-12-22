#!/usr/bin/env python3
"""Crea, indexa y revisa tu segundo cerebro. Solo necesita Python 3.8 o superior.

  python3 cerebro.py crear   ~/mi-cerebro    carpetas y archivos de inicio (nunca pisa lo que ya hay)
  python3 cerebro.py indice  ~/mi-cerebro    rehace el índice: una línea por nota
  python3 cerebro.py revisar ~/mi-cerebro    enlaces rotos, notas sueltas y posibles claves o datos personales

No borra nada, no se conecta a internet y no enseña las claves que encuentra: solo dice dónde están.
"""
import pathlib, re, sys, unicodedata

CARPETAS = {
    "negocio": "Decisiones, precios, oferta y zona",
    "procesos": "Cómo se hace cada cosa",
    "herramientas": "Qué usas y para qué",
    "conceptos": "Ideas, objeciones y guiones",
    "proyectos": "Lo que está en marcha",
    "fuentes": "Material en bruto. No se modifica",
    "skills": "Copia de tus skills",
}
INI, FIN = "<!-- indice:inicio -->", "<!-- indice:fin -->"

PLANTILLAS = {
    "00-INICIO.md": "# Quién soy\n\n- **Nombre y negocio:** [pendiente]\n- **Zona:** [pendiente]\n- **A quién ayudo:** [pendiente]\n"
                    "- **Cómo hablo:** [pendiente]\n- **Mis reglas:** [pendiente]\n",
    "hot.md": "# Lo último\n\nLo más reciente, arriba. Unas 500 palabras como mucho.\n",
    "log.md": "# Diario\n\nSolo se añade al final. Formato: `## [AAAA-MM-DD] tipo | Título · quién lo escribió`.\n",
    "conexiones.md": "# Conexiones\n\nSolo nombres y pasos. **Nunca claves.**\n\n| IA o herramienta | Cuenta | Lee | Escribe | Cómo se conecta |\n|---|---|---|---|---|\n",
    "index.md": f"# Índice\n\n{INI}\n{FIN}\n",
    "AGENTS.md": """# Cómo se trabaja con este cerebro

Estas reglas valen para cualquier IA y cualquier cuenta.

## Al empezar
1. Trae lo último: `git pull`.
2. Lee `00-INICIO.md`, después `hot.md` y después `index.md`.
3. Abre solo las notas que necesite la tarea.
4. Si existe `graphify-out/graph.json` y la pregunta es de cómo se relaciona algo, consulta primero el mapa.

## Al terminar
1. Guarda lo que valga para otro día: decisiones, procesos, ideas y problemas resueltos.
2. Mejor actualizar una nota que duplicarla. Nota nueva: su resumen en una frase y enlaces `[[así]]`.
3. Pon lo más reciente en `hot.md`. Apúntalo en `log.md` con tu nombre y tu cuenta, por ejemplo «Claude, cuenta personal».
4. Rehaz el índice, revisa y sube los cambios. Antes de subir, mira qué entra.

## Nunca
- Claves, contraseñas ni datos personales de clientes.
- Borrar notas. Si algo ya no vale, márcalo como antiguo.
- Escribir dos IAs a la vez. Primero acaba una y sube; después la otra trae los cambios.
""",
    "CLAUDE.md": "@AGENTS.md\n",
    "GEMINI.md": "@AGENTS.md\n",
    ".gitignore": ".env\n.env.*\n*.pem\n*.key\n*credenciales*\n*.sqlite\n*.db\n*.dump\n*.sql\n*.csv\n*.xls\n*.xlsx\nclientes/\n.DS_Store\ngraphify-out/cache/\n",
}
SECRETOS = [
    ("posible clave", r"\b(?:sk-[\w-]{16,}|gh[pousr]_\w{20,}|github_pat_\w{20,}|AKIA[0-9A-Z]{16}|AIza[\w-]{30,}|xox[abprs]-[\w-]{10,}|eyJ[\w-]{20,}\.[\w-]{10,})"),
    ("clave privada", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ("posible contraseña", r"(?i)\b(?:contraseña|password|passwd|api[_ -]?key|token|secret)\b\s*[:=]\s*[\"'`]?[^\s\"'`|\[\]]{8,}"),
    ("correo", r"[\w.+-]+@[\w-]+\.[a-z]{2,}"),
    ("teléfono", r"(?<![\w-])(?:\+34[ .-]?)?[6789]\d{2}[ .-]?\d{3}[ .-]?\d{3}(?!\w)"),
    ("DNI o NIE", r"\b(?:\d{8}|[XYZ]\d{7})-?[A-Z]\b"),
    ("cuenta bancaria", r"\bES\d{2}(?: ?\d{4}){5}\b"),
]


def leer(p):
    return p.read_text(encoding="utf-8", errors="replace")


def igual(t):
    return unicodedata.normalize("NFC", t).strip().lower()


def notas(raiz):
    """Notas que se indexan: las de las carpetas, sin fuentes, skills ni carpetas ocultas o generadas."""
    fuera = {"fuentes", "skills", "graphify-out", "node_modules"}
    for p in sorted(raiz.rglob("*.md")):
        partes = p.relative_to(raiz).parts
        if len(partes) > 1 and partes[0] not in fuera and not any(x.startswith(".") for x in partes):
            yield p


def datos(p):
    t = leer(p)
    cab = re.match(r"---\n(.*?)\n---\n", t, re.S)
    tit = re.search(r"^title:\s*[\"']?(.+?)[\"']?\s*$", cab.group(1), re.M) if cab else None
    cuerpo = t[cab.end():] if cab else t
    res = re.search(r"^>\s*(.+)$", cuerpo, re.M)
    return (tit.group(1) if tit else p.stem.replace("-", " ").capitalize()), (res.group(1).strip() if res else ""), cuerpo


def crear(raiz):
    raiz.mkdir(parents=True, exist_ok=True)
    n = 0
    for c in CARPETAS:
        (raiz / c).mkdir(exist_ok=True)
        if not any((raiz / c).iterdir()):
            (raiz / c / ".gitkeep").touch()
    for nombre, texto in PLANTILLAS.items():
        if not (raiz / nombre).exists():
            (raiz / nombre).write_text(texto, encoding="utf-8")
            n += 1
    print(f"Listo: {raiz}\n{len(CARPETAS)} carpetas y {n} archivos nuevos. Lo que ya existía no se ha tocado.")


def indice(raiz):
    grupos = {}
    for p in notas(raiz):
        tit, res, _ = datos(p)
        grupos.setdefault(p.relative_to(raiz).parts[0], []).append(f"- [[{p.stem}]] · {tit}" + (f": {res}" if res else ""))
    orden = [c for c in CARPETAS if c in grupos] + [c for c in sorted(grupos) if c not in CARPETAS]
    bloque = "\n\n".join(f"## {c.capitalize()}\n{CARPETAS.get(c, '')}\n\n".replace("\n\n\n", "\n\n") + "\n".join(grupos[c]) for c in orden)
    f = raiz / "index.md"
    t = leer(f) if f.exists() else "# Índice\n"
    nuevo = f"{INI}\n{bloque}\n{FIN}"
    if INI in t and FIN in t:
        t = t[:t.index(INI)] + nuevo + t[t.index(FIN) + len(FIN):]
    else:
        t = t.rstrip() + "\n\n" + nuevo + "\n"
    f.write_text(t, encoding="utf-8")
    print(f"Índice al día: {sum(map(len, grupos.values()))} notas en {len(grupos)} carpetas.")


def revisar(raiz):
    lista = list(notas(raiz))
    enlace = re.compile(r"\[\[([^\]|#]+)")
    destinos, entran, avisos, graves = {}, set(), [], []
    for p in raiz.rglob("*.md"):
        partes = p.relative_to(raiz).parts
        if partes[0] not in ("graphify-out", "skills") and not any(x.startswith(".") for x in partes):
            destinos.setdefault(igual(p.stem), []).append(p)
    ind = {igual(x) for x in enlace.findall(leer(raiz / "index.md"))} if (raiz / "index.md").exists() else set()
    for p in lista:
        r = p.relative_to(raiz)
        _, res, cuerpo = datos(p)
        for x in enlace.findall(re.sub(r"```.*?```|`[^`\n]*`", "", cuerpo, flags=re.S)):
            k = igual(x.split("/")[-1])
            if k not in destinos:
                avisos.append(f"Enlace roto: {r} → [[{x}]]")
            elif k != igual(p.stem):
                entran.add(k)
        if not res:
            avisos.append(f"Sin resumen de una frase: {r}")
        if len(cuerpo.split()) > 1200:
            avisos.append(f"Muy larga, mejor partirla: {r} ({len(cuerpo.split())} palabras)")
        if igual(p.stem) not in ind:
            avisos.append(f"No está en el índice: {r}")
    avisos += [f"Nadie la enlaza: {p.relative_to(raiz)}" for p in lista if igual(p.stem) not in entran]
    avisos += [f"Nombre repetido: {', '.join(str(x.relative_to(raiz)) for x in v)}" for v in destinos.values() if len(v) > 1]
    hot = raiz / "hot.md"
    if hot.exists() and len(leer(hot).split()) > 600:
        avisos.append(f"hot.md se ha hecho largo ({len(leer(hot).split())} palabras). Deja lo más reciente.")
    for p in sorted(raiz.rglob("*")):
        partes = p.relative_to(raiz).parts
        if not p.is_file() or ".git" in partes or partes[0] == "graphify-out" or p.stat().st_size > 5_000_000:
            continue
        crudo = p.read_bytes()
        if b"\0" in crudo[:4000]:
            continue
        for i, linea in enumerate(crudo.decode("utf-8", "replace").splitlines(), 1):
            for que, patron in SECRETOS:
                if re.search(patron, linea):
                    graves.append(f"{que}: {p.relative_to(raiz)}, línea {i}")
    print(f"{len(lista)} notas revisadas.")
    if graves:
        print("\nMÍRALO ANTES DE SUBIR (no se enseña el dato):\n" + "\n".join("  ! " + g for g in graves))
    if avisos:
        print("\nPara ordenar:\n" + "\n".join("  - " + a for a in avisos))
    if not graves and not avisos:
        print("Todo en orden.")
    return 1 if graves else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # para la consola de Windows
    if len(sys.argv) != 3 or sys.argv[1] not in ("crear", "indice", "revisar"):
        sys.exit(__doc__)
    ruta = pathlib.Path(sys.argv[2]).expanduser().resolve()
    if sys.argv[1] != "crear" and not ruta.is_dir():
        sys.exit(f"No encuentro la carpeta {ruta}")
    sys.exit({"crear": crear, "indice": indice, "revisar": revisar}[sys.argv[1]](ruta) or 0)
