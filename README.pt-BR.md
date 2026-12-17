<p align="center"><img src="assets/demo.gif" alt="ARA 1122 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1122 logo" width="120"></p>

# ARA 1122 — Diário de Ansiedade

**Seus gatilhos, sua evolução, sua máquina — um diário privado do que você mesmo registra, semana a semana.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1122/actions/workflows/ci.yml/badge.svg)

> ⚠️ **Leia isto primeiro.** O ARA 1122 é um diário pessoal de autoconhecimento. Ele **não** diagnostica ansiedade nem qualquer condição, **não** interpreta sintomas clinicamente e **não** substitui um profissional de saúde mental. A intensidade (0–10) é a sua autodeclaração subjetiva. **Em crise, ou se você puder se machucar ou machucar outros, procure ajuda profissional, uma pessoa de confiança e o serviço de emergência local imediatamente** (no Brasil, o **CVV 188** é gratuito e atende 24h).

## O que faz

O ARA 1122 é um diário local de registros relacionados à ansiedade escritos por você: data, intensidade autodeclarada (0–10), gatilhos, sintomas percebidos, horas de sono, estratégias que você usou e uma nota. A partir desses registros, ele resume a sua própria evolução:

- Gráfico de intensidade média semanal (herói) com linha diária, gerado pelo próprio código
- Nuvem de gatilhos e listas de frequência de gatilhos, sintomas percebidos e estratégias
- Tendência (primeira metade × segunda metade + inclinação por dia) e sequências de dias registrados
- Correlação sono × intensidade (r de Pearson), sempre rotulada como **observação pessoal, não causalidade**
- Formulário para adicionar registro e análise de JSON na própria página
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline com dados fictícios

## Interface

![ARA 1122](assets/print.png)

## Gráfico gerado pelo próprio código

![grafico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1122 demo
./bin/ara1122 demo --lang pt        # en | pt | es
./bin/ara1122 journal exemplo/diario.json
./bin/ara1122 grafico assets/grafico.svg
./bin/ara1122 serve   # http://127.0.0.1:11220
make check
```

## Demo determinística

Diário fictício fixo, três semanas completas (2026-11-23 a 2026-12-13), data de referência 2026-12-17:

```text
ARA 1122 — Diário de Ansiedade (demo, referência 2026-12-17)
21 registros · 2026-11-23..2026-12-13 · intensidade média (autodeclarada) 5.48
- média semanal 2026-11-23: 6.86 (7 registros)
- média semanal 2026-11-30: 5.57 (7 registros)
- média semanal 2026-12-07: 4.0 (7 registros)
gatilhos mais frequentes: work deadline x7, news x5, caffeine x3, family x3, traffic x3
sintomas percebidos: tension x9, restlessness x5, irritability x3, racing heart x3, stomach knot x3
estratégias usadas: walk x7, journaling x5, breathing pause x4, limit news x4, call a friend x3
tendência: down (-2.15) · sequência atual (dias): 21 · sono x intensidade r (observação pessoal, não causalidade): -0.992
Diário pessoal apenas: sem diagnóstico, sem leitura clínica, não substitui profissional de saúde mental. Em crise, procure ajuda profissional / emergência local (Brasil: CVV 188).
```

## Exemplo de entrada

Veja [`exemplo/diario.json`](exemplo/diario.json) — dados fictícios e fixos, totalmente offline. Cada registro: `{"date", "intensity" (0–10), "triggers" [], "symptoms" [], "sleep_hours", "strategies" [], "note"}`.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1122","porta":11220}` |
| GET | `/api/demo` | análise do diário demo determinístico |
| POST | `/api/journal` | analisa `{"entries":[...]}` |

## Testes

```bash
make test
make check   # build + testes + diff byte a byte do gráfico + demo + exemplo
```

Os testes cobrem a matemática do núcleo, validação, o gráfico determinístico, a API local e a página trilíngue (mesmo conjunto de chaves i18n em EN/PT/ES, seletor, aviso de crise nos três idiomas), além dos três READMEs linkados.

## Privacidade

Roda só em `127.0.0.1:11220`, offline, sem telemetria, sem CDN e sem nuvem. Seu diário nunca sai da sua máquina — os registros existem apenas nos arquivos/JSON que você fornece e na aba do seu navegador. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

- Diário pessoal de autoconhecimento apenas: registra o que **você** declara e conta/faz médias disso. **Não** diagnostica, **não** interpreta sintomas clinicamente, **não** sugere tratamento e **não** substitui um profissional de saúde mental.
- A intensidade é uma autodeclaração subjetiva; uma média semanal subindo ou descendo não é uma medida clínica de melhora ou piora.
- Frequências de gatilhos/sintomas e a correlação sono × intensidade são observações das suas próprias anotações — correlação não é causalidade, e um gatilho frequente não é prova de causa.
- Os dados da demo são fictícios. Se a ansiedade está afetando a sua vida, fale com um profissional qualificado; em crise, procure ajuda imediatamente (Brasil: CVV 188, gratuito, 24h; em outros lugares, o número de emergência local).

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
