"""Artifact population, social learning rules and known discovery/loss trace for Study 24."""

from __future__ import annotations

import math
import random
import statistics

LEARNERS = 24
GENERATIONS = 16
COMPONENTS = 6
DEMO_BUDGET = 2
SHIFT_GENERATION = 8
SEEDS = 10
SEED_BASE = 24000
ENV_A = (5.0, 4.0, 3.0, -1.0, -2.0, -3.0)
ENV_B = (-3.0, -2.0, -1.0, 5.0, 4.0, 3.0)
POLICIES = ("prestige_bias", "payoff_biased_copying", "individual_search")
INITIAL_ON_PROBABILITY = 0.25
COPY_MUTATION_PROBABILITY = 0.15
SEARCH_EXPLORATION_PROBABILITY = 0.10


def payoff(artifact: tuple[int, ...] | list[int], weights: tuple[float, ...]) -> float:
    if len(artifact) != len(weights):
        raise ValueError("Artifact and weight lengths differ")
    return float(sum(weight * int(bit) for weight, bit in zip(weights, artifact)))


def weights_for_generation(generation: int) -> tuple[float, ...]:
    return ENV_A if generation <= SHIFT_GENERATION else ENV_B


def flip_one_bit(artifact: tuple[int, ...], rng: random.Random) -> tuple[int, ...]:
    bits = list(artifact)
    index = rng.randrange(COMPONENTS)
    bits[index] = 1 - bits[index]
    return tuple(bits)


def choose_demo(demos: list[dict], policy: str, weights: tuple[float, ...]) -> dict:
    if policy == "prestige_bias":
        return max(demos, key=lambda demo: (demo["prestige"], payoff(demo["artifact"], weights), -demo["owner"]))
    if policy == "payoff_biased_copying":
        return max(
            demos,
            key=lambda demo: (payoff(demo["artifact"], weights), demo["prestige"], -demo["owner"]),
        )
    raise ValueError(f"choose_demo does not apply to {policy}")


def simulate_population(policy: str, seed: int) -> dict:
    if policy not in POLICIES:
        raise ValueError(f"Unknown policy {policy}")
    rng = random.Random(SEED_BASE + seed * 1000 + POLICIES.index(policy))
    population = []
    for owner in range(LEARNERS):
        artifact = tuple(1 if rng.random() < INITIAL_ON_PROBABILITY else 0 for _ in range(COMPONENTS))
        population.append({"artifact": artifact, "prestige": rng.random() * 0.5, "owner": owner})
    initial_mean = statistics.fmean(payoff(member["artifact"], ENV_A) for member in population)
    rediscoveries = 0
    demonstration_events = 0
    generation_means: list[float] = []
    for generation in range(1, GENERATIONS + 1):
        weights = weights_for_generation(generation)
        next_population = []
        for learner in range(LEARNERS):
            demos = [population[rng.randrange(LEARNERS)] for _ in range(DEMO_BUDGET)]
            demonstration_events += DEMO_BUDGET
            own = population[learner]
            if policy == "prestige_bias":
                base = choose_demo(demos, policy, weights)
                source = base["artifact"]
                child = flip_one_bit(source, rng) if rng.random() < COPY_MUTATION_PROBABILITY else source
                prestige = base["prestige"] + 1.0
            elif policy == "payoff_biased_copying":
                base = choose_demo(demos, policy, weights)
                source = base["artifact"]
                child = flip_one_bit(source, rng) if rng.random() < COPY_MUTATION_PROBABILITY else source
                prestige = base["prestige"] + 1.0
            else:
                # Individual search still receives the two demonstrations but ignores them.
                source = own["artifact"]
                candidate = flip_one_bit(source, rng)
                if payoff(candidate, weights) >= payoff(source, weights) or rng.random() < SEARCH_EXPLORATION_PROBABILITY:
                    child = candidate
                else:
                    child = source
                prestige = own["prestige"]
            gained = [index for index in range(COMPONENTS) if child[index] == 1 and source[index] == 0]
            if gained and payoff(child, weights) > payoff(source, weights):
                rediscoveries += 1
            next_population.append({"artifact": child, "prestige": prestige, "owner": learner})
        population = next_population
        generation_means.append(statistics.fmean(payoff(member["artifact"], weights) for member in population))
    end_env_a = generation_means[SHIFT_GENERATION - 1]
    first_env_b = generation_means[SHIFT_GENERATION]
    final_env_b = statistics.fmean(generation_means[-4:])
    best_artifact_env_b = max(payoff(member["artifact"], ENV_B) for member in population)
    return {
        "policy": policy,
        "seed": seed,
        "initial_mean_payoff": round(initial_mean, 9),
        "end_env_a_mean_payoff": round(end_env_a, 9),
        "retained_improvement_a": round(end_env_a - initial_mean, 9),
        "first_env_b_mean_payoff": round(first_env_b, 9),
        "final_env_b_mean_payoff": round(final_env_b, 9),
        "post_shift_recovery": round(final_env_b - first_env_b, 9),
        "best_artifact_env_b": round(best_artifact_env_b, 9),
        "independent_rediscoveries": rediscoveries,
        "demonstrations_per_learner": DEMO_BUDGET,
        "demonstration_events": demonstration_events,
        "shift_generation": SHIFT_GENERATION,
    }


def run_all_populations() -> list[dict]:
    rows = []
    for policy in POLICIES:
        for seed in range(SEEDS):
            rows.append(simulate_population(policy, seed))
    return rows


def known_discovery_loss_trace() -> dict:
    raw_events = [
        {"stage": "initial", "artifact": [0, 0, 0, 0, 0, 0], "prestige": 0.1, "action": "founder"},
        {"stage": "discovery", "artifact": [1, 0, 0, 0, 0, 0], "prestige": 0.2, "action": "mutate_on"},
        {"stage": "retained_transmission", "artifact": [1, 0, 0, 0, 0, 0], "prestige": 0.6, "action": "copy_high_payoff"},
        {"stage": "prestige_loss", "artifact": [0, 0, 1, 0, 0, 0], "prestige": 2.5, "action": "copy_high_prestige"},
    ]
    events = []
    for event in raw_events:
        events.append({**event, "payoff_env_a": round(payoff(event["artifact"], ENV_A), 9)})
    expected_payoffs = [0.0, 5.0, 5.0, 3.0]
    replayed = [event["payoff_env_a"] for event in events]
    checks = {
        "trace_matches_expected": replayed == expected_payoffs,
        "discovery_increases_payoff": replayed[1] > replayed[0],
        "retained_improvement_kept": replayed[2] == replayed[1],
        "prestige_loss_decreases_payoff": replayed[3] < replayed[2],
        "loss_chosen_by_higher_prestige": events[3]["prestige"] > events[2]["prestige"],
        "known_discovery_and_loss_replayed": replayed == expected_payoffs
        and replayed[1] > replayed[0]
        and replayed[3] < replayed[2],
    }
    return {"environment": "ENV_A", "weights": list(ENV_A), "events": events, "checks": checks}


def is_finite_row(row: dict) -> bool:
    numeric = (
        "initial_mean_payoff",
        "end_env_a_mean_payoff",
        "retained_improvement_a",
        "first_env_b_mean_payoff",
        "final_env_b_mean_payoff",
        "post_shift_recovery",
        "best_artifact_env_b",
    )
    return all(math.isfinite(float(row[key])) for key in numeric)
