use std::collections::{HashMap, HashSet};
use std::fs::File;
use std::io::{BufReader, Read};
use std::time::Instant;

fn load_placer(path: &str) -> HashMap<(u32, u8, u8, u8), u8> {
    let f = File::open(path).unwrap();
    let mut r = BufReader::new(f);
    let mut buf = Vec::new();
    r.read_to_end(&mut buf).unwrap();
    assert_eq!(buf.len() % 7, 0);
    let mut map = HashMap::with_capacity(buf.len() / 7);
    for c in buf.chunks_exact(7) {
        let mask = (c[0] as u32) | ((c[1] as u32) << 8) | ((c[2] as u32) << 16);
        map.insert((mask, c[3], c[4], c[5]), c[6]);
    }
    map
}

fn load_presenter(path: &str) -> HashMap<(u32, u8, u8), u8> {
    let f = File::open(path).unwrap();
    let mut r = BufReader::new(f);
    let mut buf = Vec::new();
    r.read_to_end(&mut buf).unwrap();
    assert_eq!(buf.len() % 6, 0);
    let mut map = HashMap::with_capacity(buf.len() / 6);
    for c in buf.chunks_exact(6) {
        let mask = (c[0] as u32) | ((c[1] as u32) << 8) | ((c[2] as u32) << 16);
        map.insert((mask, c[3], c[4]), c[5]);
    }
    map
}

fn verify_placer_dag(
    n: usize,
    total: u32,
    val: u16,
    table: &HashMap<(u32, u8, u8, u8), u8>,
    mask: u32,
    s0: u8,
    s1: u8,
    c_rem: u32,
    memo: &mut HashSet<(u32, u8, u8)>,
    leaves: &mut u64,
) {
    if !memo.insert((mask, s0, s1)) {
        return;
    }
    let placed = total - c_rem;
    let s2 = (placed - s0 as u32 - s1 as u32) as u16;
    if mask == 0 {
        *leaves += 1;
        assert!(s2 >= s1 as u16);
        assert!((s2 - s1 as u16) >= val, "Placer terminal failed: ({},{},{})", s0, s1, s2);
        return;
    }

    let mut distinct = [0u16; 3];
    let dlen = if s0 as u16 == s1 as u16 && s1 as u16 == s2 {
        distinct[0] = s0 as u16; 1
    } else if s0 == s1 {
        distinct[0] = s0 as u16; distinct[1] = s2; 2
    } else if s1 as u16 == s2 {
        distinct[0] = s0 as u16; distinct[1] = s1 as u16; 2
    } else {
        distinct[0] = s0 as u16; distinct[1] = s1 as u16; distinct[2] = s2; 3
    };

    for i in 0..dlen {
        let b = distinct[i];
        let coin = *table.get(&(mask, s0, s1, b as u8)).expect("missing placer rule");
        assert!(coin >= 1 && (coin as usize) <= n);
        let bit = 1u32 << (coin - 1);
        assert!((mask & bit) != 0, "illegal coin {} for mask {}", coin, mask);

        let (o0, o1) = if b == s0 as u16 {
            (s1 as u16, s2)
        } else if b == s1 as u16 {
            (s0 as u16, s2)
        } else {
            (s0 as u16, s1 as u16)
        };
        let nb = b + coin as u16;
        let (ns0, ns1) = if nb <= o0 {
            (nb, o0)
        } else if nb <= o1 {
            (o0, nb)
        } else {
            (o0, o1)
        };
        verify_placer_dag(n, total, val, table, mask ^ bit, ns0 as u8, ns1 as u8, c_rem - coin as u32, memo, leaves);
    }
}

fn verify_presenter_dag(
    n: usize,
    total: u32,
    val: u16,
    table: &HashMap<(u32, u8, u8), u8>,
    mask: u32,
    s0: u8,
    s1: u8,
    c_rem: u32,
    memo: &mut HashSet<(u32, u8, u8)>,
    leaves: &mut u64,
) {
    if !memo.insert((mask, s0, s1)) {
        return;
    }
    let placed = total - c_rem;
    let s2 = (placed - s0 as u32 - s1 as u32) as u16;
    if mask == 0 {
        *leaves += 1;
        assert!(s2 >= s1 as u16);
        assert!((s2 - s1 as u16) <= val, "Presenter terminal failed: ({},{},{})", s0, s1, s2);
        return;
    }

    let b = *table.get(&(mask, s0, s1)).expect("missing presenter rule") as u16;
    assert!(b == s0 as u16 || b == s1 as u16 || b == s2, "invalid basket {}", b);

    let (o0, o1) = if b == s0 as u16 {
        (s1 as u16, s2)
    } else if b == s1 as u16 {
        (s0 as u16, s2)
    } else {
        (s0 as u16, s1 as u16)
    };

    for coin in 1..=n {
        let bit = 1u32 << (coin - 1);
        if (mask & bit) != 0 {
            let nb = b + coin as u16;
            let (ns0, ns1) = if nb <= o0 {
                (nb, o0)
            } else if nb <= o1 {
                (o0, nb)
            } else {
                (o0, o1)
            };
            verify_presenter_dag(n, total, val, table, mask ^ bit, ns0 as u8, ns1 as u8, c_rem - coin as u32, memo, leaves);
        }
    }
}

fn main() {
    let dir = std::env::args().nth(1).unwrap();
    for &n in &[17usize, 18usize] {
        let total = (n * (n + 1) / 2) as u32;
        let full_mask = ((1u64 << n) - 1) as u32;

        let t0 = Instant::now();
        let placer = load_placer(&format!("{}/a392305_n{}_placer.bin", dir, n));
        let mut p_memo = HashSet::new();
        let mut p_leaves = 0u64;
        verify_placer_dag(n, total, 7, &placer, full_mask, 0, 0, total, &mut p_memo, &mut p_leaves);
        println!("n={} PLACER VERIFIED: {} rules, {} visited states, {} terminal states, margin >= 7 in {:?}",
                 n, placer.len(), p_memo.len(), p_leaves, t0.elapsed());
        drop(placer);
        drop(p_memo);

        let t1 = Instant::now();
        let presenter = load_presenter(&format!("{}/a392305_n{}_presenter.bin", dir, n));
        let mut o_memo = HashSet::new();
        let mut o_leaves = 0u64;
        verify_presenter_dag(n, total, 7, &presenter, full_mask, 0, 0, total, &mut o_memo, &mut o_leaves);
        println!("n={} PRESENTER VERIFIED: {} rules, {} visited states, {} terminal states, margin <= 7 in {:?}",
                 n, presenter.len(), o_memo.len(), o_leaves, t1.elapsed());
    }
}
