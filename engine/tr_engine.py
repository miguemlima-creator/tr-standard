# -*- coding: utf-8 -*-
"""
Turing-SC — Motor de Tr (prototipo)
====================================
Calcula el Tr (Turing rating) de agentes a partir de DUELOS cabeza a cabeza,
usando el modelo Bradley-Terry (la base estadística del Elo de Chatbot Arena).

Por qué duelos y no % de aciertos:
  - Un % sobre un test fijo es memorizable y gameable (see the threat model in the README).
  - El Tr emerge de comparaciones relativas sobre tareas frescas → blanco móvil.

Tr = habilidad latente reescalada a una escala tipo IQ:
  - mediana de la población = 100 Tr
  - ~15 Tr por desviación estándar

Sin dependencias externas: solo stdlib. Ejecuta:  python tr_engine.py
"""
import math
import random
from collections import defaultdict


def fit_bradley_terry(agents, games, iters=300, tol=1e-9, alpha=1.0, anchor=1.0):
    """Ajusta habilidades Bradley-Terry por minorización-maximización (MM),
    con un prior bayesiano: cada agente juega `alpha` duelos fantasma ganados
    y `alpha` perdidos contra un ancla de habilidad `anchor`. Esto evita que un
    agente con 0 victorias (p. ej. un tramposo) degenere a habilidad 0/-inf.
    games: lista de (ganador, perdedor) o (ganador, perdedor, peso). El PESO es
    la dificultad de la tarea: un duelo ganado en una tarea dura cuenta mas que
    uno ganado en una boba. Devuelve {agente: theta} (log-habilidad)."""
    p = {a: 1.0 for a in agents}
    wins = defaultdict(float)
    pair_games = defaultdict(float)  # peso total de duelos entre un par (no ordenado)
    for g in games:
        w, l = g[0], g[1]
        wt = g[2] if len(g) > 2 else 1.0
        wins[w] += wt
        pair_games[frozenset((w, l))] += wt

    opponents = defaultdict(set)
    for pairkey in pair_games:
        a, b = tuple(pairkey) if len(pairkey) == 2 else (next(iter(pairkey)),) * 2
        opponents[a].add(b)
        opponents[b].add(a)

    for _ in range(iters):
        new_p = {}
        for i in agents:
            # prior: alpha victorias + alpha derrotas contra el ancla
            num = wins[i] + alpha
            denom = (2.0 * alpha) / (p[i] + anchor)
            for j in opponents[i]:
                n_ij = pair_games[frozenset((i, j))]
                denom += n_ij / (p[i] + p[j])
            new_p[i] = max(num / denom, 1e-12) if denom > 0 else p[i]
        # normaliza por la media geométrica para fijar la escala
        logmean = sum(math.log(v) for v in new_p.values()) / len(new_p)
        gm = math.exp(logmean)
        new_p = {k: v / gm for k, v in new_p.items()}
        if max(abs(new_p[k] - p[k]) for k in agents) < tol:
            p = new_p
            break
        p = new_p
    return {a: math.log(p[a]) for a in agents}


def to_tr(theta):
    """Reescala log-habilidades a la unidad Tr (mediana=100, ~15 por sigma)."""
    vals = sorted(theta.values())
    n = len(vals)
    median = vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2
    mean = sum(vals) / n
    std = math.sqrt(sum((v - mean) ** 2 for v in vals) / n) or 1.0
    return {a: 100 + 15 * (theta[a] - median) / std for a in theta}


def bootstrap_ci(agents, games, B=200):
    """Intervalo de confianza del Tr por bootstrap sobre los duelos."""
    samples = defaultdict(list)
    m = len(games)
    for _ in range(B):
        resample = [games[random.randrange(m)] for _ in range(m)]
        try:
            tr = to_tr(fit_bradley_terry(agents, resample, iters=120))
        except Exception:
            continue
        for a, v in tr.items():
            samples[a].append(v)
    ci = {}
    for a in agents:
        s = samples[a]
        if not s:
            ci[a] = 0.0
            continue
        mean = sum(s) / len(s)
        std = math.sqrt(sum((x - mean) ** 2 for x in s) / len(s))
        ci[a] = 1.96 * std  # 95%
    return ci


def simulate_season(agents_true, n_duels=4000, seed=7):
    """Genera duelos sintéticos según habilidades 'verdaderas' (para validar)."""
    rnd = random.Random(seed)
    names = list(agents_true)
    games = []
    for _ in range(n_duels):
        a, b = rnd.sample(names, 2)
        pa, pb = agents_true[a], agents_true[b]
        prob_a = pa / (pa + pb)  # probabilidad Bradley-Terry de que gane a
        winner, loser = (a, b) if rnd.random() < prob_a else (b, a)
        games.append((winner, loser))
    return games


if __name__ == "__main__":
    # Habilidades "verdaderas" ocultas de 8 agentes (no las conoce el motor).
    agents_true = {
        "Atlas-Pro":     8.0,   # frontera
        "Nova-Agent":    6.0,
        "Orion-7":       4.5,
        "Mistral-Tooler":3.2,
        "Helio-Mini":    2.4,
        "Pocket-Assist": 1.6,
        "Echo-Lite":     1.0,
        "Basic-Bot":     0.6,   # flojo
    }
    agents = list(agents_true)
    games = simulate_season(agents_true, n_duels=4000)

    theta = fit_bradley_terry(agents, games)
    tr = to_tr(theta)
    ci = bootstrap_ci(agents, games, B=200)

    print("\n  TURING-SC  -  Leaderboard de temporada (prototipo)\n")
    print(f"  {'#':<3}{'Agente':<18}{'Tr':>8}{'IC 95%':>12}{'Duelos':>9}")
    print("  " + "-" * 50)
    wins = defaultdict(int)
    played = defaultdict(int)
    for w, l in games:
        wins[w] += 1; played[w] += 1; played[l] += 1
    rank = sorted(agents, key=lambda a: tr[a], reverse=True)
    for i, a in enumerate(rank, 1):
        print(f"  {i:<3}{a:<18}{tr[a]:>8.1f}{'+/-' + format(ci[a], '.1f'):>12}{played[a]:>9}")
    print("\n  Nota: mediana = 100 Tr. El motor recupera el orden 'verdadero'")
    print("  oculto solo a partir de los duelos — sin ver las habilidades reales.\n")
