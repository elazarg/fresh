"""Validate the editable Markdown register and replay checks by ID or track."""
import argparse
from collections import Counter
from dataclasses import dataclass
from graphlib import TopologicalSorter
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CHECKS = {
    "accessibility": "complexity/structural-complexity/check_accessibility.py",
    "shared": "complexity/structural-complexity/check_shared_budget.py",
    "noisy": "complexity/structural-complexity/check_noisy_address.py",
    "experiment": "complexity/structural-complexity/check_experiment_ratio.py",
    "prior": "complexity/structural-complexity/check_prior_gap.py",
    "defects": "complexity/structural-complexity/check_boolean_barriers.py",
    "attainment": "complexity/structural-complexity/attainment.py",
    "expected": "complexity/structural-complexity/expected_cost.py",
    "composition": "complexity/structural-complexity/check_composition.py",
    "online": "complexity/structural-complexity/check_online.py",
    "calls": "complexity/structural-complexity/check_calls.py",
    "forgetting": "complexity/structural-complexity/check_forgetting.py",
    "exclusion": "complexity/structural-complexity/check_exclusion.py",
    "rectangles": "complexity/structural-complexity/check_rectangles.py",
    "transfer": "complexity/structural-complexity/check_transfer.py",
    "helpers": "complexity/structural-complexity/check_helpers.py",
    "patches": "complexity/structural-complexity/check_patches.py",
    "rank_helper": "complexity/structural-complexity/check_projection_rank.py",
    "relational": "complexity/structural-complexity/check_relational.py",
    "hidden_choice": "complexity/structural-complexity/check_hidden_choice.py",
    "path_tests": "complexity/structural-complexity/check_path_tests.py",
    "many": "complexity/structural-complexity/check_many.py",
    "prices": "complexity/structural-complexity/check_prices.py",
    "entropy_menus": "complexity/structural-complexity/check_entropy_menus.py",
    "bank_games": "complexity/structural-complexity/check_bank_games.py",
    "last_level": "complexity/structural-complexity/check_last_level.py",
    "one_repeat": "complexity/structural-complexity/check_one_repeat.py",
    "continuations": "complexity/structural-complexity/check_continuations.py",
    "path_budgets": "complexity/structural-complexity/check_path_budgets.py",
    "path_witnesses": "complexity/structural-complexity/check_path_witnesses.py",
    "threshold_witnesses": "complexity/structural-complexity/check_threshold_witnesses.py",
    "choice_budget": "complexity/structural-complexity/check_choice_budget.py",
    "pooled_access": "complexity/structural-complexity/check_pooled_access.py",
    "seed_lists": "complexity/complexity-field-test/promise/check_seed_lists.py",
    "seed_fourier": "complexity/complexity-field-test/promise/check_seed_fourier.py",
    "compact_rows": "complexity/structural-complexity/check_compact_rows.py",
    "hamming_tests": "complexity/structural-complexity/check_hamming_tests.py",
    "seed_repetition": "complexity/complexity-field-test/promise/check_seed_repetition.py",
    "library_loss": "complexity/structural-complexity/check_library_loss.py",
    "sparse_certificates": "complexity/structural-complexity/check_sparse_certificates.py",
    "linear_bank": "complexity/complexity-field-test/promise/check_linear_bank.py",
    "seed_probes": "complexity/complexity-field-test/promise/check_seed_probes.py",
    "posterior_lists": "complexity/structural-complexity/check_posterior_lists.py",
    "shared_verification": "complexity/structural-complexity/check_shared_verification.py",
    "noisy_shortlists": "complexity/structural-complexity/check_noisy_shortlists.py",
    "cosine_menus": "complexity/complexity-field-test/promise/check_cosine_menus.py",
    "menu_entropy": "complexity/complexity-field-test/promise/check_menu_entropy.py",
    "menu_memory": "complexity/complexity-field-test/promise/check_menu_memory.py",
    "counter_deadline": "complexity/complexity-field-test/promise/check_counter_deadline.py",
    "wide": "complexity/independent-set-search/check_wide.py",
    "pairing": "complexity/independent-set-search/check_pairing.py",
    "portfolio": "complexity/erasure/check_portfolio.py",
    "addresses": "complexity/equilibrium-storage/check_addresses.py",
    "storage": "complexity/equilibrium-storage/check_storage.py",
    "ordered": "complexity/complexity-field-test/promise/check_ordered.py",
    "erasure": "complexity/erasure/check.py",
    "small_width": "complexity/erasure/check_small_width.py",
    "threshold": "complexity/erasure/check_threshold.py",
    "wagers": "complexity/erasure/check_wagers.py",
    "clean_bit": "complexity/erasure/check_clean_bit.py",
    "return_error": "complexity/erasure/check_return_error.py",
    "local_marginals": "complexity/erasure/check_local_marginals.py",
    "integer_vectors": "complexity/erasure/check_integer_vectors.py",
    "exchangeable": "complexity/erasure/check_exchangeable.py",
    "two_times": "complexity/erasure/check_two_times.py",
    "observation_times": "complexity/erasure/check_observation_times.py",
    "hidden_histories": "complexity/erasure/check_hidden_histories.py",
    "observation_value": "complexity/complexity-field-test/promise/check_observation_value.py",
    "regular_classes": "complexity/erasure/check_regular_classes.py",
    "random_classes": "complexity/erasure/check_random_classes.py",
    "progress": "complexity/erasure/check_progress.py",
    "repricing": "complexity/structural-complexity/check_repricing.py",
    "group_layers": "complexity/erasure/check_layers.py",
    "joint_preview": "complexity/structural-complexity/check_joint_preview.py",
    "fork_products": "complexity/erasure/check_forks.py",
    "fractional_width": "complexity/erasure/check_fractional.py",
    "all_jumps": "complexity/erasure/check_jumps.py",
    "reuse_paths": "complexity/erasure/check_reuse.py",
    "seed_algebra": "complexity/erasure/check_seed_algebra.py",
    "refresh": "complexity/erasure/check_refresh.py",
    "prediction_trees": "complexity/erasure/check_prediction_trees.py",
    "three_runs": "complexity/erasure/check_three_runs.py",
    "offline_returns": "complexity/erasure/check_offline_returns.py",
    "scarce_preview": "complexity/structural-complexity/check_scarce_preview.py",
    "expectation": "complexity/structural-complexity/check_expectation.py",
    "rate_probes": "complexity/structural-complexity/check_rate_probes.py",
    "rare_changes": "complexity/structural-complexity/check_rare_changes.py",
    "negative_gates": "complexity/galactic-hints/tests/check_negative_gates.py",
    "two_tables": "complexity/galactic-hints/tests/check_two_tables.py",
    "two_orders": "complexity/erasure/check_two_orders.py",
    "one_record": "complexity/erasure/check_one_record.py",
    "fc_parts": "complexity/foundations/check_parts.py",
    "fc_replacement": "complexity/foundations/check_replacement.py",
    "fc_audit": "complexity/foundations/check_audit.py",
    "fc_transport": "complexity/foundations/check_transport.py",
    "fc_future": "complexity/foundations/check_future.py",
    "fc_deadlines": "complexity/foundations/check_deadlines.py",
    "fc_shears": "complexity/foundations/check_shears.py",
    "fc_pair_dials": "complexity/foundations/check_pair_dials.py",
    "fc_class_readers": "complexity/foundations/check_class_readers.py",
    "fc_noisy_registers": "complexity/foundations/check_noisy_registers.py",
    "fc_coalitions": "complexity/foundations/check_coalitions.py",
    "fc_hidden_resets": "complexity/foundations/check_hidden_resets.py",
    "fc_pair_learning": "complexity/foundations/check_pair_learning.py",
    "fc_feedback_search": "complexity/foundations/check_feedback_search.py",
    "fc_local_erasure": "complexity/foundations/check_local_erasure.py",
    "fc_cascades": "complexity/foundations/check_cascades.py",
    "fc_erasure_rate": "complexity/foundations/check_erasure_rate.py",
    "fc_efficient_counts": "complexity/foundations/check_efficient_counts.py",
    "fc_shared_outputs": "complexity/foundations/check_shared_outputs.py",
    "fc_hidden_degrees": "complexity/foundations/check_hidden_degrees.py",
    "fc_message_shape": "complexity/foundations/check_message_shape.py",
    "fc_bounded_obstructions": "complexity/foundations/check_bounded_obstructions.py",
    "fc_fixed_scores": "complexity/foundations/check_fixed_scores.py",
    "fc_linear_penalty": "complexity/foundations/check_linear_penalty.py",
    "fc_seven_answers": "complexity/foundations/check_seven_answers.py",
    "fc_moving_tests": "complexity/foundations/check_moving_tests.py",
    "fc_folding": "complexity/foundations/check_folding.py",
    "fc_order_memory": "complexity/foundations/check_order_memory.py",
    "fc_noisy_return": "complexity/foundations/check_noisy_return.py",
    "correlated_streams": "complexity/erasure/check_correlated_streams.py",
    "compatible_cuts": "complexity/erasure/check_compatible_cuts.py",
    "one_dependency": "complexity/erasure/check_one_dependency.py",
    "spending_loss": "complexity/erasure/check_spending_loss.py",
    "exact_depths": "complexity/structural-complexity/check_exact_depths.py",
    "deadline_levels": "complexity/structural-complexity/check_deadline_levels.py",
    "universal_entropy": "complexity/structural-complexity/check_universal_entropy.py",
    "explicit_orders": "complexity/erasure/check_explicit_orders.py",
    "deadline_threshold": "complexity/structural-complexity/check_deadline_threshold.py",
    "exact_levels": "complexity/structural-complexity/check_exact_levels.py",
    "random_omissions": "complexity/structural-complexity/check_random_omissions.py",
    "anchor_entropy": "complexity/structural-complexity/check_anchor_entropy.py",
    "visit_counts": "complexity/erasure/check_visit_counts.py",
    "hidden_rows": "complexity/structural-complexity/check_hidden_rows.py",
    "exact_threshold": "complexity/structural-complexity/check_exact_threshold.py",
    "protected_samples": "complexity/structural-complexity/check_protected_samples.py",
    "balanced_cells": "complexity/structural-complexity/check_balanced_cells.py",
    "sparse_cuts": "complexity/erasure/check_sparse_cuts.py",
    "many_answers": "complexity/structural-complexity/check_many_answers.py",
    "long_computations": "complexity/structural-complexity/check_long_computations.py",
    "count_boundaries": "complexity/structural-complexity/check_count_boundaries.py",
    "shared_vector": "complexity/structural-complexity/check_shared_vector.py",
    "marked_visits": "complexity/erasure/check_marked_visits.py",
    "path_concentration": "complexity/galactic-hints/tests/check_path_concentration.py",
    "advance_answers": "complexity/erasure/check_advance_answers.py",
    "tilted_entropy": "complexity/structural-complexity/check_tilted_entropy.py",
    "omitted_column": "complexity/structural-complexity/check_omitted_column.py",
    "hidden_bank": "complexity/structural-complexity/check_hidden_bank.py",
    "means": "complexity/galactic-hints/tests/check_expectations.py",
    "smoothing": "complexity/erasure/check_smoothing.py",
    "curve": "complexity/erasure/check_curve.py",
    "terminal": "complexity/erasure/check_terminal.py",
    "extremes": "complexity/erasure/check_er9_review.py",
    "five": "complexity/erasure/check_five.py",
    "tape": "complexity/erasure/check_tape.py",
    "source": "complexity/erasure/check_source.py",
    "audit": "complexity/erasure/check_audit.py",
    "order": "complexity/erasure/check_order.py",
    "sharp": "complexity/erasure/check_sharp.py",
    "feedback": "complexity/independent-set-search/check_feedback.py",
    "delayed": "complexity/independent-set-search/check_delay.py",
    "stages": "complexity/independent-set-search/check_stages.py",
    "loads": "complexity/independent-set-search/check_loads.py",
    "envelope": "complexity/erasure/check_envelope.py",
    "updates": "complexity/update-cost/check.py",
    "short": "complexity/update-cost/check_short.py",
    "local": "complexity/update-cost/check_local.py",
    "integral": "complexity/erasure/check_integral.py",
    "repetition": "complexity/complexity-field-test/promise/check_repetition.py",
    "comparisons": "complexity/complexity-field-test/promise/check_comparisons.py",
    "timing": "complexity/complexity-field-test/promise/check_timing.py",
    "total_cuts": "complexity/complexity-field-test/check_total_cuts.py",
    "three_blocks": "complexity/complexity-field-test/check_three_blocks.py",
    "extra_visit": "complexity/complexity-field-test/check_extra_visit.py",
    "group_powers": "complexity/complexity-field-test/check_group_powers.py",
    "split_factor": "complexity/complexity-field-test/check_split_factor.py",
    "contrast": "time/blind-sampling/check_contrast.py",
    "waits": "time/blind-sampling/check_waits.py",
    "sampling": "time/blind-sampling/check.py",
    "rotation": "time/blind-sampling/check_rotation.py",
    "length": "sources/missing-fields/second/check_fixed_length.py",
    "ratio": "sources/missing-fields/second/check_ratio.py",
    "layers": "sources/missing-fields/second/check_layers.py",
    "cost": "sources/missing-fields/second/check_cost.py",
    "growth": "sources/missing-fields/second/check_growth.py",
    "digits": "sources/missing-fields/second/check_digits.py",
    "second": "sources/missing-fields/second/check.py",
    "survey": "sources/missing-fields/check.py",
    "coins": "observation/emergent-observability/tests/check_coins.py",
    "memory": "observation/emergent-observability/tests/check_memory.py",
    "four": "observation/emergent-observability/tests/check_four.py",
    "gap": "observation/emergent-observability/tests/check_gap.py",
    "eight": "observation/emergent-observability/tests/check_persistent.py",
    "chains": "observation/emergent-observability/tests/check.py",
    "seven": "observation/emergent-observability/experiments/seven.py",
    "overlap": "observation/emergent-observability/tests/check_ramsey.py",
}
OPEN = ("active", "ready", "blocked", "parked")
CLOSED = ("proof", "exact", "numeric", "refuted")


@dataclass(frozen=True)
class Entry:
    state: str
    needs: tuple[str, ...]
    title: str
    check: str
    source: str = ""


def validate_link(url):
    path, _, anchor = url.partition("#")
    file = (HERE / path).resolve()
    if not file.is_relative_to(ROOT) or not file.is_file():
        raise ValueError(f"missing local source {url}")
    if anchor:
        headings = re.findall(r"^#+ (.+)$", file.read_text(), re.M)
        slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
        if anchor not in slugs:
            raise ValueError(f"missing heading {url}")


def register(markdown):
    rows = {}
    table = markdown.split("## Work register\n", 1)[-1].split("\n## ", 1)[0]
    for line in table.splitlines():
        if not line.strip() or line.startswith(("| ID |", "|---")):
            continue
        if "|" not in line:
            continue
        if not (line.startswith("|") and line.endswith("|")):
            raise ValueError(f"malformed register line {line}")
        key, state, deps, link, check = (s.strip() for s in line[1:-1].split("|"))
        if key in rows or not re.fullmatch(r"[A-Z]{2}[1-9]\d*", key):
            raise ValueError(f"duplicate or malformed ID {key}")
        match = re.fullmatch(r"\[(.+)\]\(([^)]+)\)", link)
        if not match or state not in OPEN + CLOSED:
            raise ValueError(f"{key} needs a valid state and source link")
        validate_link(match[2])
        if check not in CHECKS and (check != "-" or state in ("exact", "numeric")):
            raise ValueError(f"{key} needs a registered check")
        rows[key] = Entry(state, () if deps == "-" else tuple(deps.split(",")), match[1], check, match[2])
    if not rows:
        raise ValueError("empty register")
    for key, item in rows.items():
        missing = set(item.needs) - rows.keys()
        if missing:
            raise ValueError(f"{key} missing prerequisites {sorted(missing)}")
        pending = [p for p in item.needs if rows[p].state in OPEN + ("refuted",)]
        if pending and item.state not in ("blocked", "parked", "refuted"):
            raise ValueError(f"{key} depends on unresolved or refuted {pending}")
        if not pending and item.state == "blocked":
            raise ValueError(f"{key} is unblocked, update its state")
    tuple(TopologicalSorter({k: v.needs for k, v in rows.items()}).static_order())
    return rows


def scripts(rows, target):
    selected = {k for k in rows if target in ("all", k, k[:2])}
    if not selected:
        raise ValueError(f"unknown track or ID {target}")
    for key in reversed(tuple(TopologicalSorter({k: v.needs for k, v in rows.items()}).static_order())):
        if key in selected:
            selected.update(rows[key].needs)
    keys = {rows[k].check for k in selected}
    return [path for name, path in CHECKS.items() if name in keys]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="show every entry")
    parser.add_argument("--check", metavar="TARGET", help="replay a track, ID or all")
    args = parser.parse_args()
    try:
        rows = register((HERE / "README.md").read_text())
        suite = scripts(rows, "all")
        if set(suite) != set(CHECKS.values()) or not all((ROOT / p).is_file() for p in suite):
            raise ValueError("missing or unused check script")
        print("Register valid.", dict(Counter(v.state for v in rows.values())))
        if args.check:
            paths = scripts(rows, args.check)
            if not paths:
                raise ValueError("no computation registered for this selection")
            for path in paths:
                print("Running", path, flush=True)
                subprocess.run([sys.executable, "-B", path], cwd=ROOT, check=True)
        else:
            for key, item in rows.items():
                if args.all or item.state in ("active", "ready"):
                    print(f"{key:5} {item.state:8} {item.title}")
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
