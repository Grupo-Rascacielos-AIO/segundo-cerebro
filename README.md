# Segundo cerebro · skill para Claude

**Que tu IA conozca tu negocio igual en todos tus ordenadores.** Tus reglas, tus procesos, tus skills y lo que vas
aprendiendo, guardado en un repositorio **privado** de GitHub que tu IA lee antes de trabajar y mantiene al día sola.
Con [Graphify](https://github.com/Graphify-Labs/graphify) además tiene un mapa de cómo se relaciona todo.

---

## Descárgala

**[⬇️ Descargar segundo-cerebro.zip](https://github.com/Grupo-Rascacielos-AIO/segundo-cerebro/releases/latest/download/segundo-cerebro.zip)**

## Dónde funciona

Funciona completa en **Claude Code** (o Codex, Cursor y otros asistentes que trabajan en tu ordenador), porque
necesita `git` para bajar y subir el cerebro y ahí se instala Graphify. En la app de Claude o en ChatGPT puede leer
el cerebro (con el conector de GitHub o subiendo sus archivos a un Proyecto), pero no mantenerlo al día sola.

## Instálala en Claude Code

```
/plugin marketplace add Grupo-Rascacielos-AIO/segundo-cerebro
/plugin install segundo-cerebro@segundo-cerebro
```

O a mano: descarga el ZIP, descomprímelo y copia la carpeta `segundo-cerebro` en `~/.claude/skills/`.

En la app de Claude: **Ajustes → Capacidades → Skills → «+» → Subir una skill** con el ZIP.

## Graphify (opcional, recomendado)

Es una herramienta gratuita y de código abierto de otro equipo. Instálala desde su página oficial
(https://github.com/Graphify-Labs/graphify). Normalmente:

```
uv tool install graphifyy
graphify install
```

## Cómo se usa: el primer mensaje

> Usa la skill segundo-cerebro. Móntame mi cerebro en un repositorio privado de GitHub llamado «mi-cerebro».
> Hazme las preguntas que necesites, de una en una, para rellenar el 00-INICIO. Antes de cada permiso, explícame qué es.

En el otro ordenador:

> Usa la skill segundo-cerebro. Conéctate a mi GitHub, descárgate «mi-cerebro», instala mis skills y léelo antes de
> empezar. Dime qué conexiones me faltan en este ordenador, sin activarlas.

Y cuando quieras el mapa:

> Pasa Graphify por mi cerebro y explícame en cinco líneas qué ha encontrado.

## Varios dispositivos

La skill incluye el manual para tener **el mismo cerebro, las mismas skills y las mismas conexiones** en todos tus
ordenadores: misma cuenta de Claude en todos, el repositorio «mi-cerebro» para lo que vive en cada ordenador
(skills de Claude Code, notas, mapa de Graphify y lista de conexiones) y lo que hay que hacer una vez en cada uno
(instalar, iniciar sesión, poner las claves). Pídeselo así:

> Usa la skill segundo-cerebro. Quiero el mismo cerebro, skills y conexiones en todos mis ordenadores. Este es el
> principal: déjalo listo y dame el texto para pegar en el segundo.

## Importante

- El repositorio tiene que ser **privado**.
- Nunca guardes dentro claves, contraseñas ni datos de clientes. La skill lo vigila, pero revísalo tú también.

---

## Qué hay dentro

- `segundo-cerebro/SKILL.md`: las instrucciones que sigue la IA.
- `scripts/empaquetar.py`: crea el ZIP para la app.

Licencia MIT. Graphify tiene su propia licencia (Apache-2.0) y no va incluido aquí.
