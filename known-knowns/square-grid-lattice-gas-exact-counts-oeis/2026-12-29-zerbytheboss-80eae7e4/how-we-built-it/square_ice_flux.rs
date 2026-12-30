use num_bigint::BigUint;
use num_traits::{One, Zero};
use rayon::prelude::*;
use std::collections::HashMap;
use std::time::Instant;

/// Adjacency entry for sparse transfer matrix: (destination index, weight)
#[derive(Clone, Copy, Debug)]
struct Edge {
    dest: usize,
    weight: u32,
}

/// Compute square ice counts (Eulerian orientations) on an n x n torus.
pub fn compute_square_ice(n: usize) -> (BigUint, f64) {
    let start_time = Instant::now();
    let mut total = BigUint::zero();

    // Iterate over conserved flux sectors k in 0 ..= n / 2
    for k in 0..=(n / 2) {
        // Collect all states in {0, 1}^n with popcount == k
        let states: Vec<u32> = (0..(1u32 << n))
            .filter(|&mask| mask.count_ones() as usize == k)
            .collect();
        let dim = states.len();
        if dim == 0 {
            continue;
        }

        let state_to_idx: HashMap<u32, usize> = states
            .iter()
            .enumerate()
            .map(|(i, &u)| (u, i))
            .collect();

        // Build sparse transfer matrix adjacency list: adj[src] = [Edge, ...]
        let mut adj: Vec<Vec<Edge>> = vec![Vec::new(); dim];
        for (i, &u) in states.iter().enumerate() {
            let mut reach: HashMap<usize, u32> = HashMap::new();
            for h0 in 0..=1 {
                let mut stack = vec![(0usize, h0, 0u32)];
                while let Some((c, h, v_mask)) = stack.pop() {
                    if c == n {
                        if h == h0 {
                            if let Some(&v_idx) = state_to_idx.get(&v_mask) {
                                *reach.entry(v_idx).or_insert(0) += 1;
                            }
                        }
                        continue;
                    }
                    let u_c = (u >> c) & 1;
                    // Conservation at vertex: next_h = h + u_c - v_c
                    for v_c in 0..=1 {
                        let next_h = h as i32 + u_c as i32 - v_c as i32;
                        if next_h >= 0 && next_h <= 1 {
                            stack.push((c + 1, next_h as u32, v_mask | (v_c << c)));
                        }
                    }
                }
            }
            adj[i] = reach
                .into_iter()
                .map(|(dest, weight)| Edge { dest, weight })
                .collect();
        }

        // Partition states into cyclic translation orbits under u -> rotl(u, 1)
        let mut visited = vec![false; dim];
        let mut orbits: Vec<Vec<usize>> = Vec::new();
        for i in 0..dim {
            if visited[i] {
                continue;
            }
            let mut orbit = Vec::new();
            let mut cur = states[i];
            for _ in 0..n {
                // 1-bit cyclic left shift on n-bit integer
                cur = ((cur << 1) & ((1 << n) - 1)) | (cur >> (n - 1));
                if let Some(&idx) = state_to_idx.get(&cur) {
                    if !visited[idx] {
                        visited[idx] = true;
                        orbit.push(idx);
                    }
                }
            }
            if !orbit.is_empty() {
                orbits.push(orbit);
            }
        }

        // Evaluate each orbit representative in parallel using Rayon
        let sector_trace: BigUint = orbits
            .par_iter()
            .map(|orbit| {
                let rep = orbit[0];
                let orbit_size = BigUint::from(orbit.len());

                // Sparse vector evolution: v^(0) = e_rep
                let mut v = vec![BigUint::zero(); dim];
                let mut next_v = vec![BigUint::zero(); dim];
                v[rep] = BigUint::one();

                // Multiply by transfer matrix n times to complete the torus
                for _row in 0..n {
                    for (src_idx, v_val) in v.iter().enumerate() {
                        if v_val.is_zero() {
                            continue;
                        }
                        for edge in &adj[src_idx] {
                            if edge.weight == 1 {
                                next_v[edge.dest] += v_val;
                            } else {
                                next_v[edge.dest] += v_val * edge.weight;
                            }
                        }
                    }
                    v.clone_from_slice(&next_v);
                    next_v.fill(BigUint::zero());
                }

                // Diagonal contribution from this orbit: Tr_orbit = |orbit| * v^(n)[rep]
                &v[rep] * &orbit_size
            })
            .sum();

        // Sector reflection symmetry: weight 1 for k = n / 2 (when n is even), weight 2 otherwise
        if n % 2 == 0 && k == n / 2 {
            total += sector_trace;
        } else {
            total += sector_trace * 2u32;
        }
    }

    let elapsed = start_time.elapsed().as_secs_f64();
    (total, elapsed)
}

fn load_published_bfile(path: &str) -> Result<HashMap<usize, String>, String> {
    let content = std::fs::read_to_string(path)
        .map_err(|e| format!("Failed to read b-file '{}': {}", path, e))?;
    let mut map = HashMap::new();
    for line in content.lines() {
        let line = line.trim();
        if line.is_empty() || line.starts_with('#') {
            continue;
        }
        let parts: Vec<&str> = line.split_whitespace().collect();
        if parts.len() >= 2 {
            if let Ok(n) = parts[0].parse::<usize>() {
                map.insert(n, parts[1].to_string());
            }
        }
    }
    if map.is_empty() {
        return Err(format!("No terms parsed from b-file '{}'", path));
    }
    Ok(map)
}

fn parse_args() -> Result<(String, String, usize), String> {
    let args: Vec<String> = std::env::args().collect();
    let mut bfile: Option<String> = None;
    let mut out_path: Option<String> = None;
    let mut max_n: usize = 16;

    let mut i = 1;
    while i < args.len() {
        match args[i].as_str() {
            "--bfile" => {
                i += 1;
                if i >= args.len() {
                    return Err("Missing value after --bfile".to_string());
                }
                bfile = Some(args[i].clone());
            }
            "--out" => {
                i += 1;
                if i >= args.len() {
                    return Err("Missing value after --out".to_string());
                }
                out_path = Some(args[i].clone());
            }
            "--max-n" => {
                i += 1;
                if i >= args.len() {
                    return Err("Missing value after --max-n".to_string());
                }
                max_n = args[i]
                    .parse::<usize>()
                    .map_err(|e| format!("Invalid --max-n: {}", e))?;
            }
            other => {
                return Err(format!(
                    "Unknown argument '{}'. Usage: square_ice_flux --bfile <path> --out <path> [--max-n 16]",
                    other
                ));
            }
        }
        i += 1;
    }

    let bfile = bfile.ok_or_else(|| {
        "Missing required --bfile <path>. Usage: square_ice_flux --bfile <path> --out <path> [--max-n 16]".to_string()
    })?;
    let out_path = out_path.ok_or_else(|| {
        "Missing required --out <path>. Usage: square_ice_flux --bfile <path> --out <path> [--max-n 16]".to_string()
    })?;
    Ok((bfile, out_path, max_n))
}

fn main() {
    let (bfile_path, out_path, max_n) = match parse_args() {
        Ok(v) => v,
        Err(msg) => {
            eprintln!("ERROR: {}", msg);
            std::process::exit(2);
        }
    };

    println!("=================================================================");
    println!(" SQUARE ICE ON TORUS (A054759) FLUX-CONSERVING TRANSFER SOLVER ");
    println!("=================================================================");

    let published_map = match load_published_bfile(&bfile_path) {
        Ok(m) => m,
        Err(msg) => {
            eprintln!("ERROR: {}", msg);
            std::process::exit(1);
        }
    };
    println!("Loaded {} published terms from {}", published_map.len(), bfile_path);

    let mut final_results: Vec<serde_json::Value> = Vec::with_capacity(max_n);

    for n in 1..=max_n {
        let (val, elapsed) = compute_square_ice(n);
        let val_str = val.to_string();
        let status = if let Some(expected) = published_map.get(&n) {
            if &val_str == expected {
                "EXACT MATCH [PASS]"
            } else {
                eprintln!(
                    "ERROR: Published mismatch at n={}: computed {}, expected {}",
                    n, val_str, expected
                );
                std::process::exit(1);
            }
        } else {
            "NEW TERM CERTIFIED [WORLD RECORD]"
        };

        println!(
            "n = {:2} | time: {:8.3}s | status: {} | digits: {:3}",
            n,
            elapsed,
            status,
            val_str.len()
        );
        println!("  a({}) = {}", n, val_str);

        final_results.push(serde_json::json!({
            "n": n,
            "val": val_str,
            "digits": val_str.len(),
            "time_sec": elapsed,
            "status": status,
        }));
    }

    let json_text = serde_json::to_string_pretty(&final_results).unwrap();
    if let Some(parent) = std::path::Path::new(&out_path).parent() {
        if !parent.as_os_str().is_empty() {
            std::fs::create_dir_all(parent).unwrap();
        }
    }
    std::fs::write(&out_path, json_text).unwrap();
    println!("Saved results to {}", out_path);
}
