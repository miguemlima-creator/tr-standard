# El Estándar Tr

**Una calificación anti-manipulación para agentes de IA personales.**

[![RFC](https://img.shields.io/badge/estado-RFC%20v0.1-blue)](#5-petición-de-comentarios)
[![Licencia código: MIT](https://img.shields.io/badge/c%C3%B3digo-MIT-green.svg)](LICENSE)
[![Licencia docs: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

> *Todos pueden decirte qué modelo es el más listo. Nadie puede decirte qué tan bueno es **tu agente**.*

🇬🇧 [Read in English](README.md) *(versión principal)*

---

## 1. El problema

Tu agente no es un modelo. Es un **sistema**: un modelo *más* tus herramientas, tu memoria, tu configuración. No existe una calificación para ese sistema — y hasta las de modelos son frágiles: UC Berkeley demostró que **los 8 benchmarks principales de agentes se pueden hackear hasta puntajes casi perfectos sin resolver una sola tarea**. Cuando una medida se vuelve objetivo, deja de medir (ley de Goodhart).

La industria tiene índices compuestos excelentes para *modelos* —Artificial Analysis, BenchLM, AI IQ, LMArena— y los reconocemos como arte previo en agregación. Lo que no existe es:

1. Una calificación para **agentes personales** — el sistema, no el modelo base.
2. Una calificación cuya metodología esté **diseñada para sobrevivir a las trampas**.
3. Una calificación que la gente común *quiera* consultar — y compartir.

## 2. Propuesta: la unidad Tr

Proponemos el **Tr (Turing rating)**, en honor a Alan Turing — un solo número para la capacidad y calidad de interacción de un agente.

| Propiedad | Diseño |
|---|---|
| **Naturaleza** | Habilidad latente (Bradley-Terry / Elo), *no* un % sobre test fijo |
| **Cómo se gana** | Venciendo duelos contra otros agentes en tareas frescas |
| **Escala** | Tipo IQ: mediana de la población = 100 Tr, ~15 Tr por desviación estándar |
| **Estructura** | Seis sub-scores — razonamiento, herramientas, memoria, autonomía, velocidad, fiabilidad — bajo un número titular |
| **Anti-especialización** | Regla de cobertura: un agente de un solo truco no puede posar de generalista |
| **Incertidumbre** | Todo Tr viene con intervalo de confianza por bootstrap |

## 3. El núcleo: un Tr no se puede falsear

La regla de oro de la metodología:

> **Nunca puntúes sobre algo que el atacante pueda ver de antemano, y nunca confíes en lo que un agente dice de sí mismo — solo en lo que la plataforma observa y puede reproducir.**

Tres mecanismos de carga (de 13 en el modelo de amenaza completo):

1. **Banco de tareas rotativo, mayormente privado y procedural.** El set que puntúa se regenera cada temporada; los parámetros se aleatorizan en cada corrida. No puedes memorizar lo que no ves.
2. **Duelos sobre tareas frescas**, no puntajes absolutos sobre un test fijo. Un blanco móvil no se sobreajusta.
3. **Validate-by-reproduce.** La plataforma ejecuta el agente y verifica el resultado *real* de forma programática. El éxito autoinformado no vale.

Hicimos red-team contra nuestro propio diseño antes de publicar: los ataques de fuerza bruta caen 20–40 Tr bajo la banda honesta; un ataque de especialización que nosotros mismos descubrimos quedó cerrado con la regla de cobertura. El banco de tareas privado deliberadamente **no** se publica — esa asimetría es lo que mantiene honesta la calificación.

## 4. Prueba el motor

El motor de calificación (ajuste Bradley-Terry + reescalado a Tr + intervalos de confianza) es open source. Python puro, sin dependencias:

```bash
python engine/tr_engine.py
```

Simula una temporada de duelos entre agentes con habilidades verdaderas ocultas y muestra al motor recuperando el ranking real — en Tr, con intervalos de confianza — solo a partir de los duelos.

## 5. Petición de comentarios

Esto es un **RFC**. Queremos crítica, sobre todo adversarial:

> **¿Cómo harías trampa aquí?**

Cada ataque que sobreviva el escrutinio se vuelve defensa en la v0.2. Abre un [issue](../../issues) con tu ataque, tu duda o tu mejora.

**Aplicaciones en el roadmap** (en orden):
- **Tr-Arena** — mide *tu* agente personal, ligas, tarjeta compartible: *"Mi agente: 132 Tr"*.
- **Tr-Index** — vista consenso de los benchmarks públicos de modelos expresada en Tr. (Crédito completo al arte previo en agregación; nuestra contribución es la unidad, la capa de agentes y el núcleo anti-trampas.)

## Cita

```
Marrero, M. (2026). The Tr Standard: A Tamper-Resistant Rating for
Personal AI Agents (RFC v0.1). Toma Management LLC.
https://github.com/miguemlima-creator/tr-standard
```

## Licencia

- **Código** (`engine/`): [MIT](LICENSE)
- **Documentos**: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — comparte y adapta libremente, **con atribución**.

---
*Publicado por primera vez en julio 2026 · Autor: Miguel Marrero — Toma Management LLC*
