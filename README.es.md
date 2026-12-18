<p align="center"><img src="assets/demo.gif" alt="ARA 1890 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1890 logo" width="120"></p>

# ARA 1890 — Planificador de Viaje a Festivales

**Fechas, entradas y alojamiento de festivales en una calle de banderines — planificado localmente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1890/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1890 compara festivales por el coste real del viaje: entrada más noches de alojamiento más transporte, por persona y por día de festival; cuenta los días hasta cada festival desde una fecha de referencia fija, marca solapamientos de fechas entre festivales a los que no puedes asistir a ambos y ordena las opciones según tu presupuesto.

- Panel oscuro premium con metáfora, paleta e interacción propias
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo offline determinista
- Gráfico SVG generado por el propio código, reproducible byte a byte

## Interfaz

![ARA 1890](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1890 demo
./bin/ara1890 plan exemplo/festivals.json
./bin/ara1890 grafico assets/grafico.svg
./bin/ara1890 serve   # http://127.0.0.1:18900
make check
```

## Demo determinista

```text
ARA 1890 — Festival Trip Planner (demo, 2026-12-18)
- Solstice Lights Festival   3d · 3 nights · per person 590.00 · total 1180.00 · 196.67/day · in 204 days
- Riverbend Folk Weekend     3d · 3 nights · per person 425.00 · total 850.00 · 141.67/day · in 205 days
- Highland Jazz Days         4d · 4 nights · per person 890.00 · total 1780.00 · 222.50/day · in 246 days
- Coastal Cinema Nights      3d · 3 nights · per person 405.00 · total 810.00 · 135.00/day · in 260 days
! overlap: Solstice Lights Festival x Riverbend Folk Weekend (pick one)
4 festivals · best value Coastal Cinema Nights · cheapest total 810.00 · within budget: Solstice Lights Festival, Riverbend Folk Weekend, Coastal Cinema Nights
```

## Entrada de ejemplo

Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente offline — mira [`exemplo/`](exemplo/).

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1890","porta":18900}` |
| GET | `/api/demo` | plan de la demo determinista en JSON |
| POST | `/api/plan` | tu entrada JSON, con la misma forma que el ejemplo |

## Pruebas

`make check` — pruebas unitarias/de integración (incluyendo paridad de diccionarios EN/PT/ES y los tres README), demo, comando en el ejemplo y diff byte a byte del gráfico.

## Privacidad

Local-first: el servidor escucha solo en 127.0.0.1, sin cuenta, sin telemetría, sin CDN y sin llamadas de red externas. Tu entrada nunca sale de tu máquina.

## Límites honestos

Precios, carteles y fechas son datos ficticios de la demo o de tu entrada; confirma siempre entradas y alojamiento en canales oficiales antes de pagar.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
