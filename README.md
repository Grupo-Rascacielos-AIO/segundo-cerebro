# Segundo cerebro

**Todas tus IAs con el mismo cerebro.** Tus reglas, tus procesos y lo que vas aprendiendo, en un repositorio **privado** de GitHub que leen Claude, ChatGPT, Codex, Gemini o Hermes. Lo explicas una vez y lo saben todas.

Trae dos skills:

| Skill | Qué hace |
|---|---|
| **segundo-cerebro** | Crea el cerebro, conecta tus IAs y tus cuentas, y lo mantiene indexado y ordenado |
| **graphify** | Hace el mapa: qué temas hay y cómo se relacionan. Es de [Graphify Labs](https://github.com/Graphify-Labs/graphify) y va aquí sin cambios |

## Instalar

**Claude Code** (escribe estas dos líneas; instala las dos skills)
```
/plugin marketplace add Grupo-Rascacielos-AIO/segundo-cerebro
/plugin install segundo-cerebro@segundo-cerebro
```

**Codex, Hermes u otra IA del ordenador**: dile «Instala las skills de https://github.com/Grupo-Rascacielos-AIO/segundo-cerebro».

**App de Claude o de ChatGPT**: descarga [segundo-cerebro.zip](https://github.com/Grupo-Rascacielos-AIO/segundo-cerebro/releases/latest/download/segundo-cerebro.zip) y súbelo sin descomprimir en el apartado de **Skills**. Ahí tu IA lee el cerebro; para crearlo y mantenerlo, usa una del ordenador.

## Empezar

> Usa la skill segundo-cerebro. Monta mi cerebro en un repositorio privado llamado «mi-cerebro». Hazme las preguntas de una en una y explícame cada permiso antes de pedirlo.

Después, conecta las demás:

> Usa la skill segundo-cerebro. Quiero conectar otra IA a mi cerebro: [cuál y con qué cuenta]. Guíame paso a paso y compruébalo al final.

Y cuando tengas unas 30 notas:

> Pasa Graphify por mi cerebro y explícame en cinco líneas qué ha encontrado.

## Quién lee y quién escribe

| Lee y escribe | Solo lee |
|---|---|
| Claude Code, Codex, Gemini CLI, Hermes | App de Claude, app de ChatGPT (según tu plan) |

Escribe una cada vez: trae lo último al empezar y sube al acabar.

## Importante

- El repositorio, siempre **privado**.
- Nunca guardes claves, contraseñas ni datos de clientes. El programa `cerebro.py revisar` avisa si encuentra algo que lo parece, pero mira tú también.
- `cerebro.py` no se conecta a internet y no borra nada. Graphify se instala aparte (`uv tool install graphifyy`) y usa tu propia IA para leer los textos.

## Licencias

`segundo-cerebro` es libre (MIT). `graphify` es de Safi Shamsi y sus colaboradores, con licencia Apache 2.0: ver la carpeta [graphify](graphify).
