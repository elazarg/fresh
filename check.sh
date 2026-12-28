#!/usr/bin/env bash
# Every check in the workspace (see README.md), grouped by subject folder.  Every script locates
# its own imports and data relative to its file, so all commands below are run from the root.
#   ./check.sh          quick set
#   ./check.sh --slow   also the multi-minute checks
# A new topic adds its checks under its subject.  Checks need no network and write nothing.
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
PY="$ROOT/.venv/bin/python"
export PYTHONDONTWRITEBYTECODE=1 PYTHONWARNINGS=ignore
SLOW=0; [ "${1:-}" = "--slow" ] && SLOW=1
pass=0; fail=0; failed=()
LOG="$(mktemp)"

report() {                    # report <status> <start> <label>
  printf '  %-4s  %4ss  %s\n' "$1" "$(( $(date +%s) - $2 ))" "$3"
  if [ "$1" = ok ]; then pass=$((pass+1)); else fail=$((fail+1)); failed+=("$3"); tail -5 "$LOG" | sed 's/^/          /'; fi
}
py() {                        # py <timeout-seconds> <script> [args...]
  local limit="$1"; shift; local start=$(date +%s)
  if timeout "$limit" "$PY" "$@" > "$LOG" 2>&1; then report ok "$start" "$*"; else report FAIL "$start" "$*"; fi
}
lean() {                      # lean <project folder>   (lake must run inside the project)
  local start=$(date +%s)
  if (cd "$1" && timeout 900 lake build > "$LOG" 2>&1); then report ok "$start" "lake build in $1"; else report FAIL "$start" "lake build in $1"; fi
}
echo "programs: equality and order of program steps"
py 60  programs/bit-arithmetic/tests/test_mbatool.py
py 60  programs/bit-arithmetic/tests/test_fingerprint_theories.py
py 120 programs/bit-arithmetic/tests/test_bitserial.py
py 120 programs/bit-arithmetic/tests/test_xorlin.py
py 120 programs/bit-arithmetic/tests/test_hygiene.py
py 180 programs/bit-arithmetic/tests/test_simplify.py
py 60  programs/bit-arithmetic/lib/universal.py
py 60  programs/bit-arithmetic/structure/lexgreedy.py 12
py 60  programs/bit-arithmetic/structure/mba_digit_certificate.py 2 8 --table
lean   programs/bit-arithmetic/lean
py 120 programs/update-orders/lib/hk_terms.py 4 20
py 60  programs/update-orders/conjecture/independent_check.py
py 60  programs/update-orders/conjecture/collide.py
py 60  programs/update-orders/conjecture/family.py
py 60  programs/update-orders/conjecture/certify.py
py 60  programs/update-orders/multitubes/accumulate.py edge
lean   programs/update-orders/multitubes/lean-sketch
py 60  programs/compositional-ties/orchestrator_check.py
py 120 programs/parsimony-algebra/topfree.py 3 4 20000
py 60  programs/test-set-principles/saturating_widths.py
py 60  programs/test-set-principles/self_injective.py
py 60  programs/splitting-grammars/bio-chem/orchestrator_check.py
py 60  programs/splitting-grammars/bio-chem/testset.py
py 60  programs/cofixed-points/duals_check.py
py 60  programs/cofixed-points/dynamics_check.py
py 60  programs/cofixed-points/feedback_frontier_check.py
py 60  programs/compositional-ties/checks.py
py 60  programs/multitubes-algorithms/control/feedback_margins_check.py
py 60  programs/multitubes-algorithms/quiver/quiver_faults_flint_check.py
py 60  programs/multitubes-algorithms/storage/check_obstacle_sweep.py
py 60  programs/multitubes-algorithms/storage/pv_cut_check.py
py 60  programs/update-orders/weights/check_integer_product_test.py
py 60  programs/update-orders/weights/check.py
py 60  programs/cofixed-points/inventory_check.py --check
echo "complexity"
py 30  complexity/index_results.py --check
py 60  complexity/galactic-hints/tests/test_crossing_identity.py
py 60  complexity/galactic-hints/tests/check_expectations.py
py 60  complexity/galactic-hints/tests/check_negative_gates.py
py 60  complexity/galactic-hints/tests/check_two_tables.py
py 60  complexity/galactic-hints/experiments/amplification.py
py 60  complexity/galactic-hints/experiments/crack.py
py 60  complexity/galactic-hints/experiments/survey_probes.py
py 120 complexity/galactic-hints/followups/zeta-transfer/verify.py
py 60  complexity/galactic-hints/followups/c7-ptolemy/verify_graph_results.py
py 60  complexity/galactic-hints/followups/growing-parameters/check.py
py 120 complexity/galactic-hints/followups/external-memory-transforms/check.py
py 120 complexity/galactic-hints/followups/two-direction-width/check.py
py 120 complexity/galactic-hints/followups/coding-price-set/check.py
py 120 complexity/galactic-hints/followups/function-computation-prices/check.py
py 120 complexity/galactic-hints/followups/memory-over-time/check.py
py 120 complexity/galactic-hints/followups/price-geometry-six-points/check.py
py 120 complexity/galactic-hints/followups/locc-spectrum-wires/check.py
py 120 complexity/galactic-hints/followups/architecture-cuts/check.py
py 60  complexity/complexity-generators/tests/test_laws.py
py 60  complexity/complexity-generators/experiments/readings.py
py 60  complexity/complexity-generators/experiments/spectrum.py
py 60  complexity/complexity-generators/experiments/copies.py
py 60  complexity/complexity-generators/tools/read.py --selftest
py 120 complexity/complexity-generators/experiments/maintain_use.py
py 60  complexity/algorithm-first/equivariant/check.py
py 60  complexity/algorithm-first/laws/check.py
py 60  complexity/algorithm-first/laws/check_readout.py
py 60  complexity/algorithm-first/normalization/check.py
py 60  complexity/algorithm-first/blur/check.py
py 60  complexity/algorithm-first/off-contract/check.py
py 60  complexity/algorithm-first/off-contract/check_debiaser.py
py 60  complexity/algorithm-first/off-contract/check_debiaser_hidden.py
py 60  complexity/algorithm-first/off-contract/check_debiaser_equilibrium.py
py 60  complexity/algorithm-first/off-contract/check_debiaser_modes.py
py 60  complexity/algorithm-first/off-contract/check_debiaser_readout.py
py 60  complexity/algorithm-first/off-contract/check_algebra.py
py 60  complexity/algorithm-first/off-contract/check_fourier.py
py 60  complexity/algorithm-first/off-contract/check_debiaser_precision.py
py 60  complexity/algorithm-first/off-contract/check_hull_rules.py
py 60  complexity/algorithm-first/off-contract/check_greedy.py
py 60  complexity/algorithm-first/off-contract/check_majority.py
py 60  complexity/algorithm-first/off-contract/check_kaczmarz.py
py 60  complexity/algorithm-first/off-contract/check_kaczmarz_quasitrees.py
py 60  complexity/algorithm-first/off-contract/check_matching.py
py 60  complexity/algorithm-first/off-contract/check_pivot_laws.py
py 60  complexity/algorithm-first/off-contract/check_majority_reset.py
py 60  complexity/algorithm-first/off-contract/check_pair_edits.py
py 60  complexity/algorithm-first/off-contract/check_scheduling.py
py 60  complexity/algorithm-first/off-contract/check_reservoir.py
py 60  complexity/algorithm-first/off-contract/check_search.py
py 60  complexity/algorithm-first/off-contract/check_sorting.py
py 60  complexity/algorithm-first/off-contract/check_sort_orbits.py
py 60  complexity/algorithm-first/off-contract/check_strings.py
py 60  complexity/algorithm-first/query-languages/check_partition_volume.py
py 60  complexity/algorithm-first/query-languages/check_exact_appearances.py
py 60  complexity/algorithm-first/query-languages/check_partitions.py
py 60  complexity/algorithm-first/swap/check.py
py 60  complexity/algorithm-first/swap/check_nearest.py
py 60  complexity/algorithm-first/transducer-census/check.py
py 60  complexity/algorithm-first/swap/check_mixed.py
py 60  complexity/auction-relaxation-gaps/check.py
py 120 complexity/algorithm-first/query-languages/check_intersecting_bases.py
py 60  complexity/comparison-profiles/check_profiles.py
py 60  complexity/complexity-field-test/contest/check_gravity_seats.py
py 60  complexity/complexity-field-test/contest/check_simple_stones.py
py 60  complexity/complexity-field-test/primer/check_example.py
py 60  complexity/complexity-field-test/promise/check.py
py 60  complexity/complexity-field-test/promise/check_timing.py
py 60  complexity/complexity-field-test/check_total_cuts.py
py 60  complexity/complexity-field-test/check_three_blocks.py
py 60  complexity/complexity-field-test/check_extra_visit.py
py 60  complexity/complexity-field-test/check_group_powers.py
py 60  complexity/complexity-field-test/check_split_factor.py
py 60  complexity/complexity-field-test/promise/check_comparisons.py
py 60  complexity/complexity-field-test/promise/check_repetition.py
py 60  complexity/complexity-field-test/promise/check_ordered.py
py 60  complexity/equilibrium-storage/check_storage.py
py 60  complexity/equilibrium-storage/check_addresses.py
py 60  complexity/update-cost/check.py
py 60  complexity/update-cost/check_short.py
py 60  complexity/update-cost/check_local.py
py 60  complexity/erasure/check.py
py 60  complexity/erasure/check_small_width.py
py 60  complexity/erasure/check_threshold.py
py 90  complexity/erasure/check_wagers.py
py 90  complexity/erasure/check_clean_bit.py
py 90  complexity/erasure/check_return_error.py
py 90  complexity/erasure/check_local_marginals.py
py 90  complexity/erasure/check_integer_vectors.py
py 90  complexity/erasure/check_exchangeable.py
py 90  complexity/erasure/check_two_times.py
py 60  complexity/erasure/check_smoothing.py
py 60  complexity/erasure/check_curve.py
py 60  complexity/erasure/check_terminal.py
py 60  complexity/erasure/check_er9_review.py
py 60  complexity/erasure/check_five.py
py 60  complexity/erasure/check_tape.py
py 60  complexity/erasure/check_source.py
py 60  complexity/erasure/check_audit.py
py 60  complexity/erasure/check_order.py
py 60  complexity/erasure/check_envelope.py
py 60  complexity/erasure/check_sharp.py
py 60  complexity/erasure/check_integral.py
py 60  complexity/erasure/check_portfolio.py
py 60  complexity/complexity-return-budgets/check.py
py 60  complexity/independent-set-search/check.py
py 60  complexity/independent-set-search/check_feedback.py
py 60  complexity/independent-set-search/check_delay.py
py 120 complexity/independent-set-search/check_stages.py
py 60  complexity/independent-set-search/check_loads.py
py 120 complexity/seven-cycle/check.py
py 60  complexity/queueing-scheduling/deadlines/check.py
py 60  complexity/princeton-algorithm-sample/check.py
py 60  complexity/queueing-scheduling/packing/check.py
py 60  complexity/queueing-scheduling/packing/check_adaptive.py
py 60  complexity/queueing-scheduling/packing/check_capacity.py
py 60  complexity/queueing-scheduling/packing/cache/check.py
py 60  complexity/queueing-scheduling/packing/headroom/check_decode_budget.py
py 60  complexity/queueing-scheduling/packing/headroom/check.py
py 60  complexity/queueing-scheduling/scheduling/check.py
py 60  complexity/queueing-scheduling/scheduling/check_depth_heavy_tail.py
py 60  complexity/queueing-scheduling/scheduling/check_optimal_boundary.py
py 60  complexity/queueing-scheduling/scheduling/check_optimal_dyadic.py
py 60  complexity/queueing-scheduling/scheduling/check_depth_quantum.py
py 60  complexity/structural-complexity/check_collisions.py
py 60  complexity/structural-complexity/check_contexts.py
py 60  complexity/structural-complexity/check_calls.py
py 60  complexity/structural-complexity/check_forgetting.py
py 60  complexity/structural-complexity/check_exclusion.py
py 60  complexity/structural-complexity/check_rectangles.py
py 60  complexity/structural-complexity/check_transfer.py
py 60  complexity/structural-complexity/check_helpers.py
py 60  complexity/structural-complexity/check_patches.py
py 60  complexity/structural-complexity/check_projection_rank.py
py 60  complexity/structural-complexity/check_relational.py
py 60  complexity/structural-complexity/check_hidden_choice.py
py 60  complexity/structural-complexity/check_path_tests.py
py 60  complexity/structural-complexity/check_many.py
py 60  complexity/structural-complexity/check_prices.py
py 60  complexity/structural-complexity/check_entropy_menus.py
py 60  complexity/structural-complexity/check_bank_games.py
py 60  complexity/structural-complexity/check_last_level.py
py 60  complexity/structural-complexity/check_one_repeat.py
py 60  complexity/structural-complexity/check_continuations.py
py 60  complexity/structural-complexity/check_path_budgets.py
py 60  complexity/structural-complexity/check_path_witnesses.py
py 60  complexity/structural-complexity/check_threshold_witnesses.py
py 60  complexity/structural-complexity/check_choice_budget.py
py 60  complexity/structural-complexity/check_pooled_access.py
py 60  complexity/complexity-field-test/promise/check_seed_lists.py
py 60  complexity/complexity-field-test/promise/check_seed_fourier.py
py 60  complexity/structural-complexity/check_compact_rows.py
py 60  complexity/structural-complexity/check_hamming_tests.py
py 60  complexity/complexity-field-test/promise/check_seed_repetition.py
py 60  complexity/structural-complexity/check_library_loss.py
py 60  complexity/structural-complexity/check_sparse_certificates.py
py 60  complexity/complexity-field-test/promise/check_linear_bank.py
py 60  complexity/complexity-field-test/promise/check_seed_probes.py
py 60  complexity/structural-complexity/check_posterior_lists.py
py 60  complexity/structural-complexity/check_noisy_shortlists.py
py 60  complexity/complexity-field-test/promise/check_cosine_menus.py
py 60  complexity/complexity-field-test/promise/check_menu_entropy.py
py 60  complexity/complexity-field-test/promise/check_menu_memory.py
py 60  complexity/independent-set-search/check_pairing.py
py 60  complexity/erasure/check_observation_times.py
py 60  complexity/structural-complexity/check_shared_verification.py
py 60  complexity/complexity-field-test/promise/check_counter_deadline.py
py 60  complexity/erasure/check_hidden_histories.py
py 60  complexity/complexity-field-test/promise/check_observation_value.py
py 60  complexity/erasure/check_regular_classes.py
py 60  complexity/erasure/check_random_classes.py
py 60  complexity/erasure/check_progress.py
py 60  complexity/structural-complexity/check_repricing.py
py 60  complexity/erasure/check_layers.py
py 60  complexity/structural-complexity/check_joint_preview.py
py 60  complexity/erasure/check_forks.py
py 60  complexity/erasure/check_fractional.py
py 60  complexity/erasure/check_jumps.py
py 60  complexity/erasure/check_reuse.py
py 60  complexity/erasure/check_seed_algebra.py
py 60  complexity/erasure/check_refresh.py
py 60  complexity/erasure/check_prediction_trees.py
py 60  complexity/erasure/check_three_runs.py
py 60  complexity/erasure/check_offline_returns.py
py 60  complexity/erasure/check_two_orders.py
py 60  complexity/erasure/check_one_record.py
py 60  complexity/foundations/check_parts.py
py 60  complexity/foundations/check_replacement.py
py 60  complexity/foundations/check_audit.py
py 60  complexity/foundations/check_transport.py
py 60  complexity/foundations/check_future.py
py 60  complexity/foundations/check_deadlines.py
py 60  complexity/foundations/check_shears.py
py 60  complexity/foundations/check_pair_dials.py
py 60  complexity/foundations/check_class_readers.py
py 60  complexity/foundations/check_noisy_registers.py
py 60  complexity/foundations/check_coalitions.py
py 60  complexity/foundations/check_hidden_resets.py
py 60  complexity/foundations/check_pair_learning.py
py 60  complexity/foundations/check_feedback_search.py
py 60  complexity/foundations/check_local_erasure.py
py 60  complexity/foundations/check_cascades.py
py 60  complexity/foundations/check_erasure_rate.py
py 60  complexity/foundations/check_efficient_counts.py
py 60  complexity/foundations/check_shared_outputs.py
py 60  complexity/foundations/check_hidden_degrees.py
py 60  complexity/foundations/check_message_shape.py
py 60  complexity/foundations/check_bounded_obstructions.py
py 60  complexity/foundations/check_fixed_scores.py
py 60  complexity/foundations/check_linear_penalty.py
py 60  complexity/foundations/check_seven_answers.py
py 60  complexity/foundations/check_moving_tests.py
py 60  complexity/foundations/check_folding.py
py 60  complexity/foundations/check_order_memory.py
py 60  complexity/foundations/check_noisy_return.py
py 60  complexity/erasure/check_correlated_streams.py
py 60  complexity/erasure/check_compatible_cuts.py
py 60  complexity/erasure/check_one_dependency.py
py 60  complexity/erasure/check_spending_loss.py
py 60  complexity/structural-complexity/check_exact_depths.py
py 60  complexity/structural-complexity/check_deadline_levels.py
py 60  complexity/structural-complexity/check_universal_entropy.py
py 60  complexity/erasure/check_explicit_orders.py
py 60  complexity/structural-complexity/check_deadline_threshold.py
py 60  complexity/structural-complexity/check_exact_levels.py
py 60  complexity/structural-complexity/check_random_omissions.py
py 60  complexity/structural-complexity/check_anchor_entropy.py
py 60  complexity/erasure/check_visit_counts.py
py 60  complexity/structural-complexity/check_hidden_rows.py
py 60  complexity/structural-complexity/check_exact_threshold.py
py 60  complexity/structural-complexity/check_protected_samples.py
py 60  complexity/structural-complexity/check_balanced_cells.py
py 60  complexity/erasure/check_sparse_cuts.py
py 60  complexity/structural-complexity/check_many_answers.py
py 60  complexity/structural-complexity/check_long_computations.py
py 60  complexity/structural-complexity/check_count_boundaries.py
py 60  complexity/structural-complexity/check_shared_vector.py
py 60  complexity/erasure/check_marked_visits.py
py 60  complexity/galactic-hints/tests/check_path_concentration.py
py 60  complexity/erasure/check_advance_answers.py
py 60  complexity/structural-complexity/check_tilted_entropy.py
py 60  complexity/structural-complexity/check_omitted_column.py
py 60  complexity/structural-complexity/check_hidden_bank.py
py 60  complexity/structural-complexity/check_scarce_preview.py
py 60  complexity/structural-complexity/check_expectation.py
py 60  complexity/structural-complexity/check_rate_probes.py
py 60  complexity/structural-complexity/check_rare_changes.py
py 60  complexity/independent-set-search/check_wide.py
py 120 complexity/structural-complexity/check_online.py
py 60  complexity/structural-complexity/check_composition.py
py 60  complexity/structural-complexity/expected_cost.py
py 120 complexity/structural-complexity/attainment.py
py 60  complexity/structural-complexity/check_accessibility.py
py 60  complexity/structural-complexity/check_shared_budget.py
py 60  complexity/structural-complexity/check_noisy_address.py
py 60  complexity/structural-complexity/check_experiment_ratio.py
py 60  complexity/structural-complexity/check_prior_gap.py
py 60  complexity/structural-complexity/check_boolean_barriers.py
py 60  complexity/structural-complexity/check_ordering.py
py 60  complexity/structural-complexity/check_reservations.py
py 60  complexity/what-crosses-the-cut/check_aggregation.py
py 60  complexity/what-crosses-the-cut/check_decoding.py
py 60  complexity/what-crosses-the-cut/check_probes.py
py 60  complexity/what-crosses-the-cut/check_degree.py
py 60  complexity/what-crosses-the-cut/check_wiring.py
echo "observation: hidden processes"
py 60  observation/emergent-observability/tests/check.py
py 60  observation/emergent-observability/tests/check_coins.py
py 60  observation/emergent-observability/tests/check_memory.py
py 60  observation/emergent-observability/tests/check_persistent.py
py 60  observation/emergent-observability/tests/check_four.py
py 60  observation/emergent-observability/tests/check_gap.py
py 60  observation/emergent-observability/tests/check_ramsey.py
py 60  observation/emergent-observability/experiments/seven.py
py 60  observation/thinned-group-sums/check.py
py 60  observation/frozen-cycle-replicas/check.py
py 60  observation/unlabelled-polynomial-triples/check.py
py 60  observation/conjugacy-class-walks/check.py
py 60  observation/folded-heat-snapshots/check.py
py 60  observation/empirical-moment-transport/check.py
py 60  observation/brownian-star/check.py
py 60  observation/phase-mask-fringes/check.py
py 60  observation/rotation-power-traces/check.py
py 60  observation/cube-tree-dice/check.py
py 60  observation/cube-tree-dice/check_loci.py
py 60  observation/cube-tree-dice/check_golden.py
py 60  observation/fair-exit-path/check.py
py 60  observation/agreement-time/check.py
py 60  observation/action-macros/action_macros_check.py
py 60  observation/adic-observers/verify.py
py 60  observation/action-response/check.py
py 60  observation/binary-verification/exact_errors_check.py
py 60  observation/binary-verification/reversible_invariants_check.py
py 60  observation/binary-verification/verifier_coalitions_check.py
py 60  observation/causal-diamond-observers/check.py
py 60  observation/physical-memory/check.py
py 60  observation/physical-memory/inverse_check.py
py 90  observation/physical-memory/quantum_check.py
py 120 observation/physical-memory/seven_check.py
py 120 observation/physical-memory/dimension_check.py
py 240 observation/physical-memory/rotation_check.py
py 60  observation/physical-memory/acceleration_check.py
py 60  observation/physical-memory/positive_check.py
py 240 observation/physical-memory/optical_check.py
py 60  observation/physical-memory/diamond_check.py
py 120 observation/physical-memory/complete_check.py
py 60  observation/physical-memory/network_check.py
py 240 observation/physical-memory/pattern_check.py
py 420 observation/physical-memory/horizon_check.py
py 420 observation/physical-memory/triple_check.py
py 600 observation/physical-memory/echo_check.py
py 240 observation/physical-memory/pass_check.py
py 240 observation/physical-memory/fragment_check.py
py 60  observation/physical-memory/closure_check.py
py 60  observation/physical-memory/view_check.py
py 90  observation/physical-memory/holography_check.py
py 120 observation/physical-memory/compact_check.py
py 60  observation/physical-memory/spaces_check.py
py 60  observation/physical-memory/orders_check.py
py 60  observation/physical-memory/recall_check.py
py 60  observation/physical-memory/middle_check.py
py 60  observation/physical-memory/loop_check.py
py 60  observation/physical-memory/places_check.py
py 90  observation/physical-memory/laws_check.py
py 60  observation/physical-memory/flat_check.py
py 60  observation/physical-memory/share_check.py
py 60  observation/physical-memory/anytime_check.py
py 60  observation/physical-memory/line_laws_check.py
py 60  observation/physical-memory/still_check.py
py 60  observation/physical-memory/count_check.py
py 60  observation/physical-memory/flow_check.py
py 60  observation/physical-memory/wind_check.py
py 60  observation/physical-memory/axioms_check.py
py 60  observation/physical-memory/tides_check.py
py 60  observation/physical-memory/cylinder_check.py
py 60  observation/physical-memory/static_check.py
py 60  observation/physical-memory/universal_check.py
py 60  observation/physical-memory/closed_check.py
py 60  observation/physical-memory/tori_check.py
py 60  observation/physical-memory/spaceforms_check.py
py 60  observation/physical-memory/collapse_check.py
py 60  observation/physical-memory/equator_check.py
py 60  observation/physical-memory/hardness_check.py
py 60  observation/physical-memory/between_check.py
py 60  observation/physical-memory/table_check.py
if [ "$SLOW" = 1 ]; then
  py 300 observation/physical-memory/short_check.py --full
  py 300 observation/physical-memory/places_check.py --full
  py 1800 observation/physical-memory/compact_check.py --full
  py 600 observation/physical-memory/line_check.py --full
  py 900 observation/physical-memory/minimal_check.py --full
  py 600 observation/physical-memory/forward_check.py --full
  py 600 observation/physical-memory/ladder_check.py
else
  py 60  observation/physical-memory/short_check.py
  py 120 observation/physical-memory/line_check.py
  py 120 observation/physical-memory/minimal_check.py
  py 120 observation/physical-memory/forward_check.py
fi
py 60  observation/energy-exchange-tomography/check.py
py 60  observation/drifting-spring-probes/check.py
py 60  observation/invisible-flips/group_silent_check.py
py 60  observation/invisible-flips/invisible_flips_check.py
py 120 observation/hard-core-separators/rarity_independent_check.py
py 60  observation/markov-observers/erased_arrivals_check.py
py 60  observation/markov-observers/postselection_check.py
py 60  observation/markov-observers/switching_check.py
py 60  observation/masked-nonequilibrium/blind_schedule_decision_check.py
py 60  observation/markov-observers/switching_filter_check.py
py 60  observation/masked-nonequilibrium/check.py
py 60  observation/masked-nonequilibrium/two_block_bound_check.py
py 60  observation/masked-nonequilibrium/schedule_language_check.py
py 60  observation/noisy-proofreading/local_correction_check.py
py 60  observation/noisy-proofreading/proofreader_witness_check.py
py 60  observation/noisy-proofreading/proofreader_extrema_check.py
py 60  observation/projection-shadows/additive_shadows_check.py
py 60  observation/projection-shadows/pair_shadows_check.py
py 60  observation/reusable-seeds/seed_check.py
py 60  observation/reusable-seeds/seed_mass_check.py
py 60  observation/reusable-seeds/seed_trace_check.py
py 60  observation/rounded-sensor-networks/rounded_degree_check.py
py 60  observation/rounded-sensor-networks/rounded_faults_check.py
py 60  observation/rounded-sensor-networks/rounded_laplacian_check.py
py 120 observation/ring-probes/absence_check.py
py 60  observation/rounded-sensor-networks/rounded_tree_check.py
py 60  observation/rounded-sensor-networks/rounded_ports_check.py
py 60  observation/static-current-probes/check.py
py 60  observation/tilt-current-audit/check_tilt.py
py 60  observation/hard-core-separators/rarity_independent_check.py cut
echo "time: clocks, returns, reversal"
py 60  time/storage-solitons/check.py
py 60  time/reflected-walks/check.py
py 30  time/near-symmetry/tests/check_fast.py
py 60  time/clock-interleavings/grid_cancellation_check.py
py 60  time/counting-distances/distance_gap_budget_check.py
py 60  time/counting-distances/equal_mass_cascade_check.py
py 60  time/counting-distances/graph_refinement_check.py
py 60  time/counting-distances/refinement_probes_check.py
py 60  time/counting-distances/uniform_transients_check.py
py 60  time/counting-distances/verify.py
py 60  time/counting-distances/zoom_rigidity_check.py
py 60  time/counting-distances/scripted_distance_gap_check.py
py 60  time/cyclic-time-reversal/arrow_check.py
py 60  time/blind-sampling/check.py
py 60  time/blind-sampling/check_rotation.py
py 60  time/blind-sampling/check_contrast.py
py 60  time/blind-sampling/check_waits.py
py 60  time/quitting-game-bounds/quitting_punishment_rate_check.py
py 60  time/stopping-clocks/quitting_clock_recovery_check.py
py 60  time/cyclic-time-reversal/arrow_check.py --extended
echo "algebra: numerals, semigroups, p-adics, curves, lattices"
py 60  algebra/word-equation-counts/check.py
py 60  algebra/cycle-walk-cancellation/check.py
py 30  algebra/greedy/nim.py
py 60  algebra/looped-numerals/tests/test_looped.py
py 60  algebra/looped-numerals/experiments/pictures.py 4
py 120 algebra/looped-numerals/experiments/primes.py 200000
py 60  algebra/looped-numerals/experiments/census.py 4
py 60  algebra/looped-numerals/experiments/base_b.py
py 60  algebra/looped-numerals/experiments/hypersets.py 4
py 60  algebra/arithmetic-spare-slots/check.py
py 60  algebra/apery-thresholds/check.py
py 60  algebra/cubic-coincidence-tripods/check.py
py 60  algebra/graph-masked-minors/rank_r_cliques_check.py
py 60  algebra/graph-masked-minors/rank_r_paired_minors_check.py
py 60  algebra/hedetniemi/check.py
py 60  algebra/hedetniemi/test_classification.py
py 60  algebra/hamming-composition/check.py
py 60  algebra/lattice-root-rigidity/check.py
py 60  algebra/looped-numerals/referee/check2b.py
py 120 algebra/looped-numerals/referee/check2c.py
py 60  algebra/looped-numerals/referee/check3.py
py 60  algebra/looped-numerals/referee/check3b.py
py 60  algebra/looped-numerals/referee/check6.py
py 60  algebra/looped-numerals/referee/check7.py
py 60  algebra/ordered-cube-zero/check.py
py 120 algebra/looped-numerals/referee/check5.py
py 60  algebra/scalar-artin-schreier/check.py
py 60  algebra/scalar-artin-schreier/check_base_curves.py
py 60  algebra/scalar-artin-schreier/check_moving_pole.py
py 60  algebra/scalar-artin-schreier/check_sparse.py
py 60  algebra/scalar-artin-schreier/check_parameters.py
py 60  algebra/scalar-artin-schreier/check_sums.py
py 60  algebra/hidden-subgroup-marks/check.py
py 60  algebra/subgroup-filters/check.py
echo "geometry and physics"
py 120 geometry-physics/gauge-orders/check.py
py 60  geometry-physics/gauge-orders/covers.py
# Reuse the existing pinned Mathlib environment for a standalone proof.
start=$(date +%s)
if (cd programs/bit-arithmetic/lean && timeout 120 lake env lean \
    ../../../geometry-physics/gauge-orders/GaugeOrder.lean > "$LOG" 2>&1); then
  report ok "$start" "geometry-physics/gauge-orders/GaugeOrder.lean"
else
  report FAIL "$start" "geometry-physics/gauge-orders/GaugeOrder.lean"
fi
py 60  geometry-physics/steiner-spin-flips/check.py
py 60  geometry-physics/orbital-gravity-traces/check.py
py 60  geometry-physics/cycle-ellipsoid-width/check.py
py 60  geometry-physics/chiral-chain-gap/check.py
py 60  geometry-physics/layer-power-inversion/check.py
py 60  geometry-physics/spline-diffusion-history/check.py
py 60  geometry-physics/zonotope-volume-tails/check.py
py 60  geometry-physics/ising-frustration/check.py
py 60  geometry-physics/collision-averaging/check.py
py 60  geometry-physics/collision-catalysts/check.py
py 60  geometry-physics/dyadic-erasure/check.py
py 60  geometry-physics/folding-cost/centers_check.py
py 60  geometry-physics/folding-cost/charge_product_check.py
py 60  geometry-physics/folding-cost/firstfold_check.py
py 60  geometry-physics/folding-cost/rank_check.py
py 60  geometry-physics/finite-heisenberg-mixing/check.py
py 60  geometry-physics/folding-cost/silent_sequences_check.py
py 60  geometry-physics/hopf-hopping-constraints/check.py
py 60  geometry-physics/matched-moment-equilibria/check.py
py 60  geometry-physics/mobile-equilibria/check.py
py 60  geometry-physics/nested-gauss-cantor/check.py
py 60  geometry-physics/orthogonal-frame-fields/check.py
py 60  geometry-physics/periodic-oscillator-blocks/check.py
py 60  geometry-physics/planar-laminate-depth/check.py
py 60  geometry-physics/polyharmonic-sign-time/check.py
py 60  geometry-physics/sine-euler-threshold/check.py
py 60  geometry-physics/square-circulations/check_mesh.py
py 60  geometry-physics/square-circulations/check_real.py
py 60  geometry-physics/square-circulations/check_phase.py
echo "sources: classification survey and tool-proposal pilots"
py 60  research/track.py
py 60  sources/missing-fields/check.py
py 60  sources/missing-fields/second/check.py
py 60  sources/missing-fields/second/check_digits.py
py 60  sources/missing-fields/second/check_cost.py
py 60  sources/missing-fields/second/check_growth.py
py 60  sources/missing-fields/second/check_fixed_length.py
py 60  sources/missing-fields/second/check_ratio.py
py 60  sources/missing-fields/second/check_layers.py
py 60  sources/tool-proposals/pilots-01/all_knots_check.py
py 60  sources/tool-proposals/pilots-03/tree_check.py
py 60  sources/tool-proposals/pilots-04/ash_check.py
py 60  sources/tool-proposals/pilots-01/shadow_number_check.py
py 60  sources/tool-proposals/pilots-04/tour_check.py
py 60  sources/tool-proposals/pilots-04/hinge_check.py
py 60  sources/tool-proposals/pilots-05/ash_check.py
py 60  sources/tool-proposals/pilots-06/leaves_check.py
py 60  sources/tool-proposals/pilots-06/pegs_check.py
py 60  sources/tool-proposals/pilots-06/pilot_trace_check.py
py 60  sources/tool-proposals/pilots-06/pivots_check.py
py 60  sources/tool-proposals/pilots-04/seam_check.py
py 60  sources/tool-proposals/pilots-08/all_dimensional_pdd_check.py
py 60  sources/tool-proposals/pilots-08/branch_derivatives_check.py
py 60  sources/tool-proposals/pilots-08/ink_mixtures_check.py
py 60  sources/tool-proposals/pilots-08/parity_pdd_check.py
py 60  sources/tool-proposals/pilots-08/welded_single_sheet_collision_check.py
py 60  sources/tool-proposals/pilots-08/branch_derivative_truncations_check.py
py 60  sources/tool-proposals/pilots-09/check_multichains.py
py 60  sources/tool-proposals/pilots-09/routing_check.py
py 60  sources/tool-proposals/pilots-09/specimen_check.py
py 60  sources/tool-proposals/pilots-10/check08.py
py 60  sources/tool-proposals/pilots-09/four_polytope_check.py
py 60  sources/tool-proposals/pilots-10/verify.py
py 60  sources/tool-proposals/pilots-11/arity_nine_check.py
py 60  sources/tool-proposals/pilots-11/check_fixtures.py
py 60  sources/tool-proposals/pilots-11/diagonal_signs_check.py
py 60  sources/tool-proposals/pilots-11/gateway_check.py
py 60  sources/tool-proposals/pilots-10/check_proposals.py

if [ $SLOW = 1 ]; then
  py 300 geometry-physics/gauge-orders/orbits.py
  echo "programs: equality and order of program steps (slow)"
  py 600 programs/bit-arithmetic/tests/test_nested.py
  py 300 programs/parsimony-algebra/verify.py
  py 300 programs/parsimony-algebra/certify.py
  py 600 programs/test-set-principles/orchestrator_check.py
  py 120 programs/splitting-grammars/bio-chem/census.py 4 10
  py 300 programs/splitting-grammars/entanglement/langstates.py
  py 300 programs/cofixed-points/inventory_check.py
  py 300 programs/cofixed-points/inventory_check.py --list
  echo "algebra: numerals, semigroups, p-adics, curves, lattices (slow)"
  py 900 algebra/looped-numerals/experiments/census.py 5
  py 300 algebra/looped-numerals/referee/check4.py
  echo "sources: tool-proposal pilots (slow)"
  py 300 sources/tool-proposals/pilots-05/midpoint_check.py
fi

rm -f "$LOG"
find "$ROOT" -name __pycache__ -not -path "$ROOT/.venv/*" -prune -exec rm -rf {} + 2>/dev/null
echo
echo "$pass passed, $fail failed"
[ $fail = 0 ] || { printf '  %s\n' "${failed[@]}"; exit 1; }
