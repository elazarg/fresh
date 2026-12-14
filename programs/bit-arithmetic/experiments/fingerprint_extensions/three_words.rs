use std::sync::atomic::Ordering::Relaxed;
use std::time::Instant;

mod bv32 {
    ruler::impl_bv!(32);

    pub fn identities() -> Vec<String> {
        let cases = [
            ("(* ?x (+ ?y ?z))", "(+ (* ?x ?y) (* ?x ?z))", true),
            ("(* ?x (& ?y ?z))", "(* ?x (| ?y ?z))", false),
            ("(* (* ?x ?y) ?z)", "(* ?x (* ?z ?y))", true),
            ("(* (* ?x ?y) ?z)", "(* ?x (* ?z ?z))", false),
            ("(^ ?x (^ ?y ?z))", "(^ ?z (^ ?x ?y))", true),
        ];
        let mut results = Vec::new();
        for (lhs, rhs, expected) in cases {
            let answer = Bv::validate(&lhs.parse().unwrap(), &rhs.parse().unwrap());
            match answer {
                ValidationResult::Valid => { assert!(expected); results.push(format!("valid {}", lhs)); }
                ValidationResult::Invalid => { assert!(!expected); results.push(format!("invalid {}", lhs)); }
                ValidationResult::Unknown => results.push(format!("unknown {}", lhs)),
            }
        }
        results
    }
}
use bv32::Bv;
#[path = "../tests/recipes/bv32.rs"]
mod stock;
#[path = "../tests/recipes/bv4_base.rs"]
mod small;

fn main() {
    let args: Vec<_> = std::env::args().collect();
    ruler::LIMIT.store(args[2].parse().unwrap(), Relaxed);
    let now = Instant::now();
    let rules = match args[1].as_str() {
        "stock32" => stock::bv32_rules().to_str_vec(),
        "stock4" => small::bv4_rules().to_str_vec(),
        "identities32" => bv32::identities(),
        _ => panic!("unknown workload"),
    };
    let elapsed = now.elapsed().as_secs_f64();
    for s in rules { println!("RULE {}", s); }
    print!("RESULT {:.9}", elapsed);
    for count in &ruler::COUNTS { print!(" {}", count.load(Relaxed)); }
    println!();
}

