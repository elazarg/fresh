use ruler::enumo::{Metric, Ruleset};
use ruler::recipe_utils::{recursive_rules, Lang};
use std::time::Instant;

mod bv32 {
    ruler::impl_bv!(32);
}

use bv32::Bv;
#[path = "../tests/recipes/bv32.rs"]
mod stock;

#[path = "../tests/recipes/bv4_base.rs"]
mod bv4;

mod bv64 {
    ruler::impl_bv!(64);
}

fn main() {
    let workload = std::env::args().nth(1).unwrap();
    ruler::BENCH_LINEAR.store(std::env::var("BENCH_LINEAR").as_deref() == Ok("1"),
                              std::sync::atomic::Ordering::Relaxed);
    let backend = std::env::var("BENCH_BACKEND").unwrap_or_default();
    ruler::BENCH_TRACE.store(backend == "stock-exact", std::sync::atomic::Ordering::Relaxed);
    ruler::BENCH_PROVE.store(!matches!(backend.as_str(), "random-z3" | "bounded-z3" | "table-z3"),
                             std::sync::atomic::Ordering::Relaxed);
    let start = Instant::now();
    let mut rules = match workload.as_str() {
        "bv32-stock" => stock::bv32_rules().to_str_vec(),
        "bv4-stock" => bv4::bv4_rules().to_str_vec(),
        "bv64-mba" | "bv64-shifts" => {
            let ops: &[&str] = if workload == "bv64-mba" {
                &["&", "|", "^", "*", "--", "+"]
            } else {
                &["<<", ">>"]
            };
            let rules: Ruleset<bv64::Bv> = recursive_rules(
                Metric::Atoms, 5,
                Lang::new(&["0", "1"], &["a", "b"], &[&["~", "-"], ops]),
                Ruleset::default(),
            );
            rules.to_str_vec()
        }
        _ => panic!("unknown workload"),
    };
    let elapsed = start.elapsed().as_secs_f64();
    rules.sort();
    for rule in &rules {
        println!("BENCH_RULE {}", rule);
    }
    let counts: Vec<_> = ruler::BENCH_COUNTS.iter()
        .map(|n| n.load(std::sync::atomic::Ordering::Relaxed)).collect();
    println!("BENCH_RESULT {} {:.9} {:?}", rules.len(), elapsed, counts);
}
