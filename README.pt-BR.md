<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1158" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1158" width="120"></p>

# ARA 1158 — Apoio de Crianças

**Suporte prático para uma criança, dividido entre quem cuida — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1158/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1158 organiza as tarefas práticas de apoio a uma criança — transporte, comida, lição de casa, burocracia de saúde (`health_admin`), descanso e outras ajudas — entre uma rede de apoio de pessoas nomeadas. Cada tarefa tem título, categoria, responsável, prazo relativo a hoje (`due_in_days`, negativo = já venceu), esforço em horas e marca de feito. A partir dessa lista, ele calcula:

- Cobertura: percentual de tarefas feitas (e de horas de esforço feitas)
- Tarefas atrasadas ainda pendentes, em ordem de prazo
- Carga pendente em horas por responsável, e quem está mais sobrecarregado
- Sugestão determinística de rebalanceamento: qual tarefa pendente mover, de quem para quem, para equilibrar a carga

- Linha do tempo verde-menta como componente-herói: uma faixa por responsável, nós âmbar nas atrasadas pendentes, nós e cartões clicáveis
- Gráfico de linha do tempo + carga pendente gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1158](assets/print.png)

## Gráfico gerado pelo próprio código

![grafico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1158 demo                 # adicione --lang pt ou --lang es
./bin/ara1158 support exemplo/apoio.json
./bin/ara1158 grafico assets/grafico.svg
./bin/ara1158 serve                # http://127.0.0.1:11580
./bin/ara1158 --version
make check
```

## Demo determinística

```text
ARA 1158 — Apoio de Crianças (demo, 2026-12-17)
-  -3d Library books return         other        Ana       0.5 h  pendente ATRASADA
-  -1d Dentist appointment          health_admin Bruno     2.0 h  pendente ATRASADA
-  +3d Meal prep for the week       food         Ana       3.0 h  pendente
10 tarefas · cobertura 40.0% · atrasadas pendentes 2 · pendentes 9.5 h
Carga por responsável (h pendentes): Ana 3.5 h · Bruno 4.0 h · Carla 1.0 h · Diego 1.0 h
Mais sobrecarregado: Bruno (4.0 h)
Rebalanceamento: mover 'Dentist appointment' de Bruno para Diego (2.0 h)
```

## Exemplo de entrada

Veja [`exemplo/apoio.json`](exemplo/apoio.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Apelidos de campos em português (`titulo`, `categoria`, `responsavel`, `prazo_dias`, `esforco_h`, `feito`) também são aceitos.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1158","porta":11580}` |
| GET | `/api/demo` | análise da demo determinística |
| POST | `/api/support` | analisa `{"tasks":[...]}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:11580`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage` (`ara1158-lang`).

## Limites honestos

É um planejador local das tarefas de apoio que você mesmo lista; os dados da demo são fictícios. Ele **não** substitui pediatra, profissionais de saúde ou educação nem a rede de proteção oficial. Em emergência, ou diante de suspeita de risco para uma criança, procure imediatamente os serviços oficiais locais.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
