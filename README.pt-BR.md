<p align="center"><img src="assets/demo.gif" alt="ARA 1890 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1890 logo" width="120"></p>

# ARA 1890 — Planejador de Viagem a Festivais

**Datas, ingressos e hospedagem de festivais numa rua só de bandeirolas — planejado localmente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1890/actions/workflows/ci.yml/badge.svg)

## O que faz

ARA 1890 compara festivais pelo custo real da viagem: ingresso mais noites de hospedagem mais transporte, por pessoa e por dia de festival; conta os dias até cada festival a partir de uma data de referência fixa, sinaliza sobreposições de datas entre festivais que você não consegue assistir aos dois e ordena as opções pelo seu orçamento.

- Dashboard escuro premium com metáfora, paleta e interação próprias
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística
- Gráfico SVG gerado pelo próprio código, reproduzível byte a byte

## Interface

![ARA 1890](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python 3, só biblioteca padrão)

```bash
./bin/ara1890 demo
./bin/ara1890 plan exemplo/festivals.json
./bin/ara1890 grafico assets/grafico.svg
./bin/ara1890 serve   # http://127.0.0.1:18900
make check
```

## Demo determinística

```text
ARA 1890 — Festival Trip Planner (demo, 2026-12-18)
- Solstice Lights Festival   3d · 3 nights · per person 590.00 · total 1180.00 · 196.67/day · in 204 days
- Riverbend Folk Weekend     3d · 3 nights · per person 425.00 · total 850.00 · 141.67/day · in 205 days
- Highland Jazz Days         4d · 4 nights · per person 890.00 · total 1780.00 · 222.50/day · in 246 days
- Coastal Cinema Nights      3d · 3 nights · per person 405.00 · total 810.00 · 135.00/day · in 260 days
! overlap: Solstice Lights Festival x Riverbend Folk Weekend (pick one)
4 festivals · best value Coastal Cinema Nights · cheapest total 810.00 · within budget: Solstice Lights Festival, Riverbend Folk Weekend, Coastal Cinema Nights
```

## Entrada de exemplo

Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline — veja [`exemplo/`](exemplo/).

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1890","porta":18900}` |
| GET | `/api/demo` | plano da demo determinística em JSON |
| POST | `/api/plan` | sua entrada JSON, no mesmo formato do exemplo |

## Testes

`make check` — testes unitários/de integração (incluindo paridade dos dicionários EN/PT/ES e os três READMEs), demo, comando no exemplo e diff byte a byte do gráfico.

## Privacidade

Local-first: o servidor escuta só em 127.0.0.1, sem conta, sem telemetria, sem CDN e sem chamada de rede externa. Sua entrada nunca sai da sua máquina.

## Limites honestos

Preços, atrações e datas são dados fictícios da demo ou da sua entrada; confirme sempre ingressos e hospedagem nos canais oficiais antes de pagar.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
