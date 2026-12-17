<p align="center"><img src="assets/demo.gif" alt="ARA 1122 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1122 logo" width="120"></p>

# ARA 1122 — Diario de Ansiedad

**Tus desencadenantes, tu evolución, tu máquina: un diario privado de lo que tú mismo registras, semana a semana.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1122/actions/workflows/ci.yml/badge.svg)

> ⚠️ **Lee esto primero.** ARA 1122 es un diario personal de autoconocimiento. **No** diagnostica ansiedad ni ninguna condición, **no** interpreta síntomas clínicamente y **no** sustituye a un profesional de salud mental. La intensidad (0–10) es tu autodeclaración subjetiva. **En una crisis, o si pudieras lastimarte o lastimar a otros, busca ayuda profesional, una persona de confianza y tu servicio de emergencia local de inmediato** (en Brasil, el **CVV 188** es gratuito y atiende 24h).

## Qué hace

ARA 1122 es un diario local de registros relacionados con la ansiedad escritos por ti: fecha, intensidad autodeclarada (0–10), desencadenantes, síntomas percibidos, horas de sueño, estrategias que usaste y una nota. A partir de esos registros resume tu propia evolución:

- Gráfico de intensidad media semanal (héroe) con línea diaria, generado por el propio código
- Nube de desencadenantes y listas de frecuencia de desencadenantes, síntomas percibidos y estrategias
- Tendencia (primera mitad × segunda mitad + pendiente por día) y rachas de días registrados
- Correlación sueño × intensidad (r de Pearson), siempre etiquetada como **observación personal, no causalidad**
- Formulario para añadir un registro y análisis de JSON en la propia página
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión con datos ficticios

## Interfaz

![ARA 1122](assets/print.png)

## Gráfico generado por el propio código

![grafico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1122 demo
./bin/ara1122 demo --lang es        # en | pt | es
./bin/ara1122 journal exemplo/diario.json
./bin/ara1122 grafico assets/grafico.svg
./bin/ara1122 serve   # http://127.0.0.1:11220
make check
```

## Demo determinista

Diario ficticio fijo, tres semanas completas (2026-11-23 a 2026-12-13), fecha de referencia 2026-12-17:

```text
ARA 1122 — Diario de Ansiedad (demo, referencia 2026-12-17)
21 registros · 2026-11-23..2026-12-13 · intensidad media (autodeclarada) 5.48
- media semanal 2026-11-23: 6.86 (7 registros)
- media semanal 2026-11-30: 5.57 (7 registros)
- media semanal 2026-12-07: 4.0 (7 registros)
desencadenantes más frecuentes: work deadline x7, news x5, caffeine x3, family x3, traffic x3
síntomas percibidos: tension x9, restlessness x5, irritability x3, racing heart x3, stomach knot x3
estrategias usadas: walk x7, journaling x5, breathing pause x4, limit news x4, call a friend x3
tendencia: down (-2.15) · racha actual (días): 21 · sueño x intensidad r (observación personal, no causalidad): -0.992
Diario personal solamente: sin diagnóstico, sin lectura clínica, no sustituye a un profesional de salud mental. En crisis, busca ayuda profesional / emergencia local (Brasil: CVV 188).
```

## Ejemplo de entrada

Mira [`exemplo/diario.json`](exemplo/diario.json): datos ficticios y fijos, totalmente sin conexión. Cada registro: `{"date", "intensity" (0–10), "triggers" [], "symptoms" [], "sleep_hours", "strategies" [], "note"}`.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1122","porta":11220}` |
| GET | `/api/demo` | análisis del diario demo determinista |
| POST | `/api/journal` | analiza `{"entries":[...]}` |

## Pruebas

```bash
make test
make check   # build + pruebas + diff byte a byte del gráfico + demo + ejemplo
```

Las pruebas cubren las matemáticas del núcleo, la validación, el gráfico determinista, la API local y la página trilingüe (mismo conjunto de claves i18n en EN/PT/ES, selector, aviso de crisis en los tres idiomas), además de los tres READMEs enlazados.

## Privacidad

Funciona solo en `127.0.0.1:11220`, sin conexión, sin telemetría, sin CDN y sin nube. Tu diario nunca sale de tu máquina: los registros existen solo en los archivos/JSON que aportas y en la pestaña de tu navegador. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

- Diario personal de autoconocimiento solamente: registra lo que **tú** declaras y lo cuenta/promedia. **No** diagnostica, **no** interpreta síntomas clínicamente, **no** sugiere tratamiento y **no** sustituye a un profesional de salud mental.
- La intensidad es una autodeclaración subjetiva; una media semanal que sube o baja no es una medida clínica de mejora o empeoramiento.
- Las frecuencias de desencadenantes/síntomas y la correlación sueño × intensidad son observaciones de tus propias notas: la correlación no es causalidad, y un desencadenante frecuente no es prueba de causa.
- Los datos de la demo son ficticios. Si la ansiedad está afectando tu vida, habla con un profesional cualificado; en crisis, busca ayuda de inmediato (Brasil: CVV 188, gratuito, 24h; en otros lugares, tu número de emergencia local).

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
