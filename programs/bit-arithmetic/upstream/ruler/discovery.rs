// Benchmark-only insertion in initialize_vars, after the stock Cartesian product.
// Add the same number of new rows in both treatments, including any duplicates.
let sampling = std::env::var("BENCH_BACKEND").unwrap();
if (2..=3).contains(&vars.len()) && sampling != "stock-exact" {
    let mut random = Pcg64::seed_from_u64(42);
    for left in 0..vars.len() {
        for right in left+1..vars.len() {
            for &(x, y) in &Self::MBA_POINTS {
                let pair = match sampling.as_str() {
                    "random-z3" => (random.gen::<BV>(), random.gen::<BV>()),
                    "bounded-z3" => (
                        BV::new(random.gen_range(0u128, 11)),
                        BV::new(random.gen_range(0u128, 11)),
                    ),
                    _ => (BV::new(u128::from(x)), BV::new(u128::from(y))),
                };
                for (i, column) in cvecs.iter_mut().enumerate() {
                    let value = if i == left { pair.0 } else if i == right { pair.1 } else { BV::ZERO };
                    column.push(Some(value));
                }
            }
        }
    }
}
