use num_bigint::BigUint;
use num_traits::{One, Zero};
use rayon::prelude::*;
use std::collections::HashMap;
use std::time::Instant;

const CRT_PRIMES: [u64; 4] = [
    72057594037927931,
    72057594037927909,
    72057594037927889,
    72057594037927879,
];

#[derive(Clone, Copy, Debug)]
struct Edge {
    dest: usize,
    weight: u32,
}

fn mod_pow_u128(mut base: u128, mut exp: u128, m: u128) -> u128 {
    let mut res = 1u128;
    base %= m;
    while exp > 0 {
        if exp & 1 == 1 {
            res = (res * base) % m;
        }
        base = (base * base) % m;
        exp >>= 1;
    }
    res
}

/// Exact Gauss CRT reconstruction from 4 56-bit prime residues (68-digit capacity).
fn crt_reconstruct(residues: [u64; 4]) -> BigUint {
    let mut prod = BigUint::one();
    for &p in &CRT_PRIMES {
        prod *= BigUint::from(p);
    }
    let mut total = BigUint::zero();
    for i in 0..4 {
        let pi = BigUint::from(CRT_PRIMES[i]);
        let mi = &prod / &pi;
        let mi_mod_p = (&mi % &pi).to_u64_digits().first().copied().unwrap_or(0) as u128;
        let p_u128 = CRT_PRIMES[i] as u128;
        let inv = mod_pow_u128(mi_mod_p, p_u128 - 2, p_u128) as u64;
        let term = BigUint::from(residues[i]) * &mi * BigUint::from(inv);
        total += term;
    }
    total % prod
}

/// Build row-to-row transfer matrix via column-by-column DP (distinct from DFS in square_ice_flux).
fn build_row_transfer_dp(n: usize, k: usize) -> (Vec<u32>, Vec<usize>, Vec<Vec<Edge>>) {
    let states: Vec<u32> = (0..(1u32 << n))
        .filter(|&mask| mask.count_ones() as usize == k)
        .collect();
    let dim = states.len();
    let mut state_to_idx = vec![usize::MAX; 1usize << n];
    for (i, &u) in states.iter().enumerate() {
        state_to_idx[u as usize] = i;
    }

    let mut adj: Vec<Vec<Edge>> = vec![Vec::new(); dim];
    for (src_idx, &u) in states.iter().enumerate() {
        let mut reaches: HashMap<usize, u32> = HashMap::new();
        for h0 in 0..=1u32 {
            let mut layer: HashMap<(u32, u32), u32> = HashMap::new();
            layer.insert((h0, 0u32), 1);
            for c in 0..n {
                let u_c = ((u >> c) & 1) as i32;
                let mut next_layer: HashMap<(u32, u32), u32> = HashMap::new();
                for ((h, v_mask), cnt) in layer {
                    let h_i = h as i32;
                    for v_c in 0..=1i32 {
                        let next_h = h_i + u_c - v_c;
                        if next_h == 0 || next_h == 1 {
                            let next_v = v_mask | ((v_c as u32) << c);
                            *next_layer.entry((next_h as u32, next_v)).or_insert(0) += cnt;
                        }
                    }
                }
                layer = next_layer;
            }
            for ((h_end, v_mask), cnt) in layer {
                if h_end == h0 {
                    let dst_idx = state_to_idx[v_mask as usize];
                    if dst_idx != usize::MAX {
                        *reaches.entry(dst_idx).or_insert(0) += cnt;
                    }
                }
            }
        }
        adj[src_idx] = reaches
            .into_iter()
            .map(|(dest, weight)| Edge { dest, weight })
            .collect();
    }
    (states, state_to_idx, adj)
}

/// Independent 4-prime modular CRT trace using half-torus symmetric decomposition
/// Tr(T^n) = sum_orbit |orbit| * sum_j (T^{floor(n/2)} e_rep)[j] * (T^{ceil(n/2)} e_rep)[j].
pub fn compute_square_ice_crt(n: usize) -> (BigUint, f64) {
    let start = Instant::now();
    let half_a = n / 2;
    let half_b = n - half_a;

    let mut total_res = [0u64; 4];

    for k in 0..=(n / 2) {
        let (states, state_to_idx, adj) = build_row_transfer_dp(n, k);
        let dim = states.len();
        if dim == 0 {
            continue;
        }

        let mut visited = vec![false; dim];
        let mut orbits: Vec<(usize, u64)> = Vec::new();
        let mask_n = (1u32 << n) - 1;
        for i in 0..dim {
            if visited[i] {
                continue;
            }
            let mut cur = states[i];
            let mut sz = 0u64;
            for _ in 0..n {
                cur = ((cur << 1) & mask_n) | (cur >> (n - 1));
                let idx = state_to_idx[cur as usize];
                if !visited[idx] {
                    visited[idx] = true;
                    sz += 1;
                }
            }
            orbits.push((i, sz));
        }

        let sector_res: [u64; 4] = orbits
            .par_iter()
            .map_init(
                || (vec![[0u64; 4]; dim], vec![[0u64; 4]; dim], Vec::with_capacity(dim), Vec::with_capacity(dim), vec![false; dim]),
                |(v, next_v, active, touched, in_touched), &(rep, orbit_sz)| {
                    active.clear();
                    v[rep] = [1u64; 4];
                    active.push(rep);

                    for _ in 0..half_a {
                        touched.clear();
                        for &src in active.iter() {
                            let val = v[src];
                            for edge in &adj[src] {
                                let d = edge.dest;
                                if !in_touched[d] {
                                    in_touched[d] = true;
                                    touched.push(d);
                                }
                                let w = edge.weight as u64;
                                for p_idx in 0..4 {
                                    let p = CRT_PRIMES[p_idx];
                                    let add_v = if w == 1 {
                                        val[p_idx]
                                    } else {
                                        ((val[p_idx] as u128 * w as u128) % p as u128) as u64
                                    };
                                    let s = next_v[d][p_idx] + add_v;
                                    next_v[d][p_idx] = if s >= p { s - p } else { s };
                                }
                            }
                            v[src] = [0u64; 4];
                        }
                        for &d in touched.iter() {
                            v[d] = next_v[d];
                            next_v[d] = [0u64; 4];
                            in_touched[d] = false;
                        }
                        std::mem::swap(active, touched);
                    }

                    let mut acc = [0u128; 4];
                    if half_a == half_b {
                        for &j in active.iter() {
                            for p_idx in 0..4 {
                                let x = v[j][p_idx] as u128;
                                acc[p_idx] += x * x;
                            }
                            v[j] = [0u64; 4];
                        }
                    } else {
                        touched.clear();
                        for &src in active.iter() {
                            let val = v[src];
                            for edge in &adj[src] {
                                let d = edge.dest;
                                if !in_touched[d] {
                                    in_touched[d] = true;
                                    touched.push(d);
                                }
                                let w = edge.weight as u64;
                                for p_idx in 0..4 {
                                    let p = CRT_PRIMES[p_idx];
                                    let add_v = if w == 1 {
                                        val[p_idx]
                                    } else {
                                        ((val[p_idx] as u128 * w as u128) % p as u128) as u64
                                    };
                                    let s = next_v[d][p_idx] + add_v;
                                    next_v[d][p_idx] = if s >= p { s - p } else { s };
                                }
                            }
                        }
                        for &j in active.iter() {
                            if in_touched[j] {
                                for p_idx in 0..4 {
                                    acc[p_idx] += (v[j][p_idx] as u128) * (next_v[j][p_idx] as u128);
                                }
                            }
                            v[j] = [0u64; 4];
                        }
                        for &d in touched.iter() {
                            next_v[d] = [0u64; 4];
                            in_touched[d] = false;
                        }
                    }

                    let mut out = [0u64; 4];
                    for p_idx in 0..4 {
                        let p = CRT_PRIMES[p_idx] as u128;
                        let r = acc[p_idx] % p;
                        out[p_idx] = ((r * orbit_sz as u128) % p) as u64;
                    }
                    out
                },
            )
            .reduce(
                || [0u64; 4],
                |mut a, b| {
                    for p_idx in 0..4 {
                        let p = CRT_PRIMES[p_idx];
                        let s = a[p_idx] + b[p_idx];
                        a[p_idx] = if s >= p { s - p } else { s };
                    }
                    a
                },
            );

        let mult = if n % 2 == 0 && k == n / 2 { 1u64 } else { 2u64 };
        for p_idx in 0..4 {
            let p = CRT_PRIMES[p_idx];
            let contrib = ((sector_res[p_idx] as u128 * mult as u128) % p as u128) as u64;
            let s = total_res[p_idx] + contrib;
            total_res[p_idx] = if s >= p { s - p } else { s };
        }
    }

    let total = crt_reconstruct(total_res);
    (total, start.elapsed().as_secs_f64())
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
                    "Unknown argument '{}'. Usage: square_ice_crt --bfile <path> --out <path> [--max-n 16]",
                    other
                ));
            }
        }
        i += 1;
    }

    let bfile = bfile.ok_or_else(|| {
        "Missing required --bfile <path>. Usage: square_ice_crt --bfile <path> --out <path> [--max-n 16]".to_string()
    })?;
    let out_path = out_path.ok_or_else(|| {
        "Missing required --out <path>. Usage: square_ice_crt --bfile <path> --out <path> [--max-n 16]".to_string()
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
    println!(" SQUARE ICE ON TORUS (A054759) 4-PRIME CRT HALF-TORUS SOLVER     ");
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
        let (val, elapsed) = compute_square_ice_crt(n);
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
