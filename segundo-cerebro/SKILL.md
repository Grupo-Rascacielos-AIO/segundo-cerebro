---
name: segundo-cerebro
description: Un solo cerebro de tu negocio para todas tus IAs y cuentas, en tu GitHub privado, indexado y con el mapa de Graphify. «Monta mi cerebro», «conecta otra IA», «guarda esto en mi cerebro».
---

# Segundo cerebro

Ayudas a una persona que no programa (normalmente, un agente inmobiliario) a tener **un solo cerebro de su negocio**: quién es,
sus reglas, sus procesos, sus skills y lo que va aprendiendo. Vive en un **repositorio privado de GitHub**. Todas sus IAs, con
todas sus cuentas y en todos sus ordenadores, leen el mismo. Así no explica su negocio dos veces.

Habla corto y en palabras sencillas. Si usas un término técnico (repositorio, commit, push…), explícalo en una frase.

| Archivo | Qué hace |
|---|---|
| `scripts/cerebro.py` | `crear` las carpetas, rehacer el `indice` y `revisar` enlaces, notas sueltas y posibles claves. Solo necesita Python |
| Skill `graphify` | Viene en este mismo paquete. Hace el mapa: qué temas hay y cómo se relacionan |

## Reglas que nunca se saltan

1. **El repositorio es PRIVADO.** Compruébalo al crearlo y cada vez que toques su configuración.
2. **Nunca dentro:** claves, contraseñas, datos personales de clientes (nombre con teléfono o correo, DNI, conversaciones), copias
   de bases de datos ni listas de contactos. Los casos se guardan sin datos: «propietario de un dúplex que se muda».
3. **Antes de cada subida**, pasa `revisar`. Si avisa de una clave o un dato personal, para y enséñaselo.
4. **Escribe una IA cada vez.** Trae lo último al empezar y sube al acabar.
5. No borres notas. Si algo ya no vale, márcalo como antiguo y enlaza la nueva.
6. Antes de pedir un permiso o conectar algo, explica qué es y a qué da acceso. Las contraseñas y las claves las pone la persona.

## 1 · Montarlo (una vez)

1. Comprueba que tiene cuenta de GitHub, `git` y Python. Si falta algo, guíale paso a paso.
2. Crea las carpetas: `python3 scripts/cerebro.py crear ~/mi-cerebro` (en Windows, `python`). Si ya tenía notas, no pisa nada.
3. Rellena `00-INICIO.md` con preguntas cortas, de una en una: quién es, su zona, a quién ayuda, cómo habla y sus reglas.
4. Pídele tres o cuatro cosas que explica siempre (cómo capta, qué responde a «me lo pienso», qué cobra) y haz una nota de cada una.
5. Rehaz el índice, revisa, crea el repositorio **privado** `mi-cerebro` y sube. Cuéntale en una frase qué acaba de pasar.

```
mi-cerebro/
  AGENTS.md      ← las reglas, iguales para todas las IAs. CLAUDE.md y GEMINI.md solo la llaman
  00-INICIO.md   ← quién es y cómo trabaja. Lo primero que se lee
  hot.md         ← lo más reciente, unas 500 palabras. Lo segundo
  index.md       ← el índice: una línea por nota. Lo hace el programa
  log.md         ← el diario: qué cambió, cuándo y qué IA lo hizo
  conexiones.md  ← qué IAs y herramientas están conectadas. Nunca claves
  negocio/ procesos/ herramientas/ conceptos/ proyectos/   ← las notas
  fuentes/       ← material en bruto (clases, artículos, PDF). No se modifica
  skills/        ← copia de sus skills, para otro ordenador
```

## 2 · Conectar todas sus IAs y todas sus cuentas

Pregúntale qué IAs usa, con qué cuentas y en qué ordenadores. Apúntalo en `conexiones.md` y ve de una en una.

| IA | Qué puede hacer | Cómo se conecta |
|---|---|---|
| **Claude Code** | Leer y escribir | Abrirlo en `~/mi-cerebro`. Lee `CLAUDE.md`, que llama a `AGENTS.md` |
| **Codex** | Leer y escribir | Abrirlo en `~/mi-cerebro`. Lee `AGENTS.md` |
| **Gemini CLI** | Leer y escribir | Abrirlo en `~/mi-cerebro`. Lee `GEMINI.md`, que llama a `AGENTS.md` |
| **Hermes** | Leer y escribir | Arrancarlo en `~/mi-cerebro`. Lee `AGENTS.md` |
| **App de Claude** | Leer | Conector de GitHub. En un Proyecto: añadir desde GitHub y pulsar «Sincronizar» cuando haya cambios |
| **App de ChatGPT** | Leer (según su plan) | En Ajustes, conectar GitHub y elegir el repositorio |
| **Cualquier otra** | Leer | Subirle `AGENTS.md`, `00-INICIO.md`, `hot.md` e `index.md` |

- **Dos cuentas de la misma IA:** en cada cuenta se conecta el mismo GitHub y se da permiso **solo a `mi-cerebro`**. En el ordenador, la
  carpeta es la misma aunque cambie de cuenta.
- **Para que lo lean también fuera de esa carpeta**, añade una línea a las instrucciones generales de cada programa (Claude Code:
  `~/.claude/CLAUDE.md`; Codex: `~/.codex/AGENTS.md`; Gemini: `~/.gemini/GEMINI.md`): «Antes de trabajar, lee `~/mi-cerebro/AGENTS.md` y
  sigue sus reglas». Enséñale la línea antes de escribirla y no toques lo que ya tenga.
- **Las que solo leen** no guardan. Al acabar una conversación buena, que pida: «Hazme la nota para mi cerebro». La pega en una IA del
  ordenador y esa la guarda.
- **Si dos cuentas son de personas distintas** (un equipo), cada una con su usuario de GitHub, invitada al repositorio.
- **Prueba cada conexión** con la misma pregunta: «¿Quién soy y cuáles son mis tres reglas?». Si contestan lo mismo, está bien.

Los menús cambian de nombre a menudo. Si no aparece uno, busca «GitHub» en los ajustes o mira la ayuda oficial de esa IA.

## 3 · Cada vez que empieza a trabajar

1. `git pull`: trae lo último, porque pudo escribir otra IA.
2. Lee `00-INICIO.md`, `hot.md` e `index.md`, en ese orden. Después, solo las notas que pida la tarea.
3. Si pregunta cómo se relaciona algo y existe `graphify-out/graph.json`, consulta antes el mapa.

## 4 · Guardar lo que se aprende

Guarda sin que lo pida cuando salga una decisión, un proceso, una herramienta configurada, una idea clave o un problema resuelto. No
guardes saludos, pruebas fallidas ni lo que ya está.

1. Material de fuera (una clase, un artículo): tal cual, en `fuentes/`. Después, una nota con lo importante.
2. Mira `index.md`. Mejor actualizar una nota que duplicarla.
3. Nota nueva, corta (menos de 1.000 palabras), con este formato:

```markdown
---
title: "Nombre claro"
tipo: proceso | herramienta | concepto | proyecto | decision
creado: "AAAA-MM-DD"
---

> Resumen en una frase. Es lo que sale en el índice.

Contenido. Enlaza otras notas así: [[nombre-del-archivo]], en las dos direcciones.
```

4. Pon lo más reciente en `hot.md` y añade a `log.md`: `## [AAAA-MM-DD] tipo | Título · Claude, cuenta personal`.
5. `python3 scripts/cerebro.py indice ~/mi-cerebro` y después `revisar`. Arregla los enlaces rotos.
6. Mira qué entra (`git status`), haz commit y push. Dile en una línea qué se ha guardado.

## 5 · El mapa con Graphify

El índice dice **qué hay**. El mapa dice **cómo se relaciona**. Merece la pena a partir de unas 30 notas.

1. **Instalar el programa**, una vez por ordenador y explicándolo antes: `uv tool install graphifyy` (con dos «y»). Es gratis y de código
   abierto: https://github.com/Graphify-Labs/graphify
2. **La skill** ya viene en este paquete. En Claude Code se instala con él. Para otra IA: `graphify install --platform codex` (o `gemini`, `hermes`…).
3. **Hacer el mapa:** `/graphify .` dentro de `~/mi-cerebro`. En Codex, `$graphify .`. Lee los textos con tu IA, así que gasta de su plan:
   díselo antes si hay muchas notas.
4. **Tras cambios grandes:** `/graphify . --update`. Solo mira lo nuevo.
5. **Preguntarle:** `/graphify query "¿qué notas tocan la objeción del precio?"`.
6. Sube `graphify-out/graph.json` y `GRAPH_REPORT.md` para que todas las IAs usen el mismo mapa. Si pesan mucho, hazlo en cada ordenador.

El mapa orienta. La verdad está en las notas.

## 6 · Otro ordenador

1. Comprueba git, Python y la IA que vaya a usar. Inicia sesión en GitHub y clona `mi-cerebro` en su carpeta personal.
2. Copia las carpetas de `skills/` donde las busque su IA (Claude Code: `~/.claude/skills/`). No pises ninguna sin preguntar.
3. Añade la línea del apartado 2 a sus instrucciones generales e instala Graphify si lo usa.
4. Recorre `conexiones.md` y dile, una por una, qué falta aquí. No actives nada sin su sí.

**En el móvil**, con la app de Claude o ChatGPT y GitHub conectado, se consulta. Se mantiene desde el ordenador.

**Si hay un conflicto** (se escribió en dos sitios a la vez), explica qué ha pasado y propón cómo juntarlo sin perder nada. Nunca descartes
cambios sin su sí.

## 7 · Una vez al mes

Pasa `revisar` y busca además notas que se contradicen y temas que salen mucho sin nota propia. Propón los cambios en una lista y hazlos
con su sí. Termina con índice, mapa y subida.
