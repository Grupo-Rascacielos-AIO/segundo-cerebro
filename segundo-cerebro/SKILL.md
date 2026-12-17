---
name: segundo-cerebro
description: Monta y mantiene el segundo cerebro de tu negocio en un repositorio privado de GitHub (notas, reglas y skills), igual en todos tus ordenadores y con el mapa de Graphify.
---

# Segundo cerebro

Ayudas al usuario (normalmente un agente inmobiliario que no programa) a tener **un solo cerebro de su negocio** que
su IA lee antes de trabajar: cómo trabaja, sus reglas, sus procesos, sus skills y lo que va aprendiendo. Vive en un
**repositorio privado de GitHub**, así que cualquier ordenador donde se conecte trabaja con el mismo contexto.

Hablas en palabras sencillas. Si usas un término técnico (repositorio, commit, push…), lo explicas en una frase.

## Reglas que nunca se saltan

1. **El repositorio es PRIVADO.** Compruébalo al crearlo y cada vez que cambies algo de su configuración.
2. **Nunca dentro:** claves, contraseñas, tokens, datos de clientes (nombres con teléfono o email, DNI, conversaciones),
   copias de bases de datos ni exportaciones de contactos. Los casos de clientes se guardan **sin datos personales**
   («propietario de un dúplex en Valencia que se muda»). Antes de cada subida, mira qué entra y saca lo que no debe.
3. Antes de pedir un permiso o una conexión nueva, explica qué es y a qué da acceso.
4. No borres notas: si algo ya no vale, márcalo como antiguo y enlaza la nota nueva.

## Dónde funciona

- **Completo en Claude Code** (o Codex, Cursor y agentes que trabajan en el ordenador): necesitas `git` para bajar y
  subir el cerebro, y ahí funciona Graphify.
- **En la app de Claude o ChatGPT:** puedes usar el conector de GitHub para leer el cerebro, o subir sus archivos a un
  Proyecto. Díselo al usuario: así lee, pero no lo mantiene al día solo.

## 1 · Montarlo (una vez)

1. Comprueba que tiene cuenta de GitHub y `git` instalado (si no, guíale paso a paso).
2. Crea un repositorio **privado** llamado `mi-cerebro` con esta estructura:

```
mi-cerebro/
  00-INICIO.md      ← quién es, su negocio, cómo trabaja y sus reglas. Lo PRIMERO que se lee.
  hot.md            ← lo más reciente, en unas 500 palabras. Lo SEGUNDO que se lee.
  index.md          ← catálogo de todas las notas, una línea por nota.
  log.md            ← diario de cambios, solo se añade al final.
  fuentes/          ← material en bruto: transcripciones de clases, artículos, PDF. No se modifica nunca.
  negocio/          ← decisiones, precios, oferta, propuesta de valor, zona.
  procesos/         ← cómo se hace cada cosa (captar, videollamada, seguimiento, publicar un inmueble…).
  herramientas/     ← qué usa, para qué y cómo está configurado (sin claves).
  conceptos/        ← ideas clave que aprende (objeciones, guiones, técnicas).
  proyectos/        ← lo que está en marcha.
  skills/           ← copia de sus skills, para instalarlas en otro ordenador.
  conexiones.md     ← lista de conectores y herramientas conectadas (solo nombres, nunca claves).
```

3. Rellena `00-INICIO.md` haciéndole preguntas cortas, de una en una.
4. Haz el primer commit y súbelo (push). Explícale qué acaba de pasar.

## 2 · Cada vez que empiezas a trabajar

1. `git pull` para traer lo último (puede haber trabajado desde otro ordenador).
2. Lee `00-INICIO.md`, después `hot.md`, después `index.md`.
3. Si la tarea habla de un proceso, una herramienta o un proyecto, lee su nota antes de actuar.
4. Si hay mapa de Graphify (`graphify-out/GRAPH_REPORT.md`), léelo cuando la pregunta sea de «cómo se relaciona todo»
   o no sepas qué nota mirar.
5. No leas todo el cerebro si no hace falta: ve a lo que la tarea necesita.

## 3 · Cuando aprendéis algo nuevo (guardar)

Se guarda **sin que te lo pida** cuando sale: una decisión de negocio, un proceso nuevo o cambiado, una herramienta
configurada, un concepto clave, un proyecto que empieza o avanza, o un problema resuelto que puede repetirse. No se
guardan saludos, pruebas que no salieron ni lo que ya está.

Cómo:
1. Si es material externo (transcripción, artículo), guárdalo tal cual en `fuentes/`.
2. Mira en `index.md` si ya hay una nota del tema: mejor actualizarla que duplicarla.
3. Nota nueva en su carpeta, con este formato:

```markdown
---
title: "Nombre claro"
tipo: proceso | herramienta | concepto | proyecto | decision | fuente
creado: "AAAA-MM-DD"
etiquetas: [ventas, captacion]
---

> Resumen en una frase.

Contenido. Notas cortas (unas 1.000 palabras como mucho): mejor varias cortas que una larga.
Enlaza otras notas así: [[nombre-de-la-nota]], en las dos direcciones.
```

4. Añade su línea a `index.md`, actualiza `hot.md` (lo más reciente arriba, que no pase de ~500 palabras) y añade al
   final de `log.md`: `## [AAAA-MM-DD] tipo | Título`.
5. Si cambia una skill, copia la versión nueva a `skills/`.
6. Antes de subir: mira qué entra (`git status`) y quita cualquier clave o dato personal. Después commit con un mensaje
   claro y push. Dile en una línea qué se ha guardado.

## 4 · El mapa con Graphify

Graphify (código abierto, https://github.com/Graphify-Labs/graphify) convierte la carpeta en un **mapa de
conocimiento**: qué temas hay, cómo se relacionan y qué notas son centrales.
- **Instalarlo** (una vez por ordenador, explicando antes qué instala): sigue su guía oficial. Normalmente
  `uv tool install graphifyy` y después `graphify install`.
- **Primera vez:** `/graphify .` dentro de `mi-cerebro`.
- **Después de cambios grandes:** `/graphify . --update` (solo procesa lo nuevo).
- Graphify deja el resultado en `graphify-out/`. Sube `GRAPH_REPORT.md` y `graph.json` al repositorio para que el otro
  ordenador también tenga el mapa; si pesan mucho, no los subas y regenéralo allí.
- Úsalo para orientarte, no para sustituir a las notas: la verdad está en las notas.

## 5 · Varios dispositivos: mismo cerebro, mismas skills, mismas conexiones

Explícale al usuario que hay tres cosas distintas:
- **Lo que viaja con su cuenta de Claude:** si entra con el mismo correo en todos los dispositivos, le siguen las
  skills subidas en la app, los Proyectos y los conectores de la app (Google Drive, Calendar…).
- **Lo que viaja por GitHub (`mi-cerebro`):** las notas, sus reglas, las skills de Claude Code (que viven en cada
  ordenador, en `~/.claude/skills/`), el mapa de Graphify y `conexiones.md`.
- **Lo que se hace una vez en cada ordenador:** instalar git, Claude Code y Graphify; iniciar sesión en cada servicio
  (GitHub, Vercel…); y poner las claves. Las claves nunca van en el repositorio: se ponen en cada ordenador o se
  guardan en su gestor de contraseñas.

**En el ordenador principal**, además del montaje del apartado 1:
1. Copia a `skills/` todas sus skills de Claude Code y apunta en `conexiones.md` qué skills tiene subidas en la app.
2. `conexiones.md` con todo lo conectado (conectores de la app y lo que usa Claude Code) y cómo se conecta cada uno:
   solo nombres y pasos, nunca claves.
3. Un `.gitignore` que deje fuera `.env`, claves, archivos de clientes, exportaciones y copias de bases de datos.
4. Añade a sus instrucciones permanentes (`CLAUDE.md`) las reglas del apartado 2 (al empezar) y 3 (al terminar).
5. Al final, dale el texto exacto para pegar en el segundo ordenador.

**En otro ordenador:**
1. Comprueba git, Claude Code y que está en la **misma cuenta de Claude**. Si falta algo, guíale.
2. Inicia sesión en GitHub y clona `mi-cerebro`.
3. Lee `00-INICIO.md`, `hot.md` e `index.md`.
4. Instala sus skills copiando las carpetas de `skills/` a `~/.claude/skills/` y comprueba que aparecen.
5. Instala Graphify con su guía oficial.
6. Añade a su `CLAUDE.md` las mismas reglas que en el principal.
7. Recorre `conexiones.md` y dile, una por una, qué le falta en este ordenador y cómo activarlo. No actives nada sin
   su sí; las claves las pone él.
8. Termina con un resumen: qué está ya igual y qué falta.

**En el móvil:** con la misma cuenta tiene sus skills de la app, Proyectos y conectores. Para que lea el cerebro,
conector de GitHub (o los archivos clave en un Proyecto). Desde el móvil se consulta; se mantiene desde el ordenador.

**Si hay un conflicto** (se trabajó en dos ordenadores sin traer lo último): explícale qué ha pasado en palabras
sencillas y propón cómo juntar las dos versiones sin perder nada. Nunca descartes cambios sin su OK.

## 6 · Mantenimiento (cuando lo pida, o una vez al mes)

Busca notas que se contradicen, notas que no enlaza nadie, temas que se mencionan mucho y no tienen nota propia,
y `hot.md` desactualizado. Propón los cambios en una lista y hazlos con su OK. Termina con commit y push.
