<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1158" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1158" width="120"></p>

# ARA 1158 — Apoyo a la Infancia

**Apoyo práctico para un niño o una niña, repartido entre quienes cuidan — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1158/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1158 organiza las tareas prácticas de apoyo a un niño o una niña — transporte, comida, tareas escolares, trámites de salud (`health_admin`), descanso y otras ayudas — entre una red de apoyo de personas nombradas. Cada tarea tiene título, categoría, responsable, plazo relativo a hoy (`due_in_days`, negativo = ya venció), esfuerzo en horas y marca de hecho. A partir de esa lista calcula:

- Cobertura: porcentaje de tareas hechas (y de horas de esfuerzo hechas)
- Tareas vencidas aún pendientes, en orden de plazo
- Carga pendiente en horas por responsable, y quién está más sobrecargado
- Sugerencia determinista de reequilibrio: qué tarea pendiente mover, de quién a quién, para equilibrar la carga

- Línea de tiempo verde menta como componente héroe: una franja por responsable, nodos ámbar en las vencidas pendientes, nodos y fichas clicables
- Gráfico de línea de tiempo + carga pendiente generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1158](assets/print.png)

## Gráfico generado por el propio código

![grafico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1158 demo                 # añade --lang pt o --lang es
./bin/ara1158 support exemplo/apoio.json
./bin/ara1158 grafico assets/grafico.svg
./bin/ara1158 serve                # http://127.0.0.1:11580
./bin/ara1158 --version
make check
```

## Demo determinista

```text
ARA 1158 — Apoyo a la Infancia (demo, 2026-12-17)
-  -3d Library books return         other        Ana       0.5 h  pendiente VENCIDA
-  -1d Dentist appointment          health_admin Bruno     2.0 h  pendiente VENCIDA
-  +3d Meal prep for the week       food         Ana       3.0 h  pendiente
10 tareas · cobertura 40.0% · vencidas pendientes 2 · pendientes 9.5 h
Carga por responsable (h pendientes): Ana 3.5 h · Bruno 4.0 h · Carla 1.0 h · Diego 1.0 h
Más sobrecargado: Bruno (4.0 h)
Reequilibrio: mover 'Dentist appointment' de Bruno a Diego (2.0 h)
```

## Ejemplo de entrada

Mira [`exemplo/apoio.json`](exemplo/apoio.json) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. También se aceptan alias de campos en portugués (`titulo`, `categoria`, `responsavel`, `prazo_dias`, `esforco_h`, `feito`).

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1158","porta":11580}` |
| GET | `/api/demo` | análisis de la demo determinista |
| POST | `/api/support` | analiza `{"tasks":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:11580`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage` (`ara1158-lang`).

## Límites honestos

Es un planificador local de las tareas de apoyo que tú mismo enumeras; los datos de la demo son ficticios. **No** sustituye al pediatra, a los profesionales de salud o educación ni a los servicios oficiales de protección infantil. Ante una emergencia, o si sospechas que un niño está en riesgo, contacta de inmediato los servicios oficiales locales.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
