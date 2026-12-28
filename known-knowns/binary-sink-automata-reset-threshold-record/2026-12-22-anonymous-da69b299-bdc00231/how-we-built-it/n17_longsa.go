// Long anneal at n = 17 (p1 needs exact rt >= 99) from a saved n=17 object,
// followed by a complete 2-opt over single-transition pairs of the best.
// Usage: go run n17_longsa.go <start.json> <evals> <seed>
package main

import (
	"encoding/json"
	"fmt"
	"math"
	"math/rand"
	"os"
)

// rt returns the exact reset threshold by BFS over subsets (int bitsets).
func rt(letters [][]int, n int, seen []int32, stamp *int32) (int, bool) {
	full := (1 << n) - 1
	*stamp++
	cur := *stamp
	frontier := []int{full}
	seen[full] = cur
	for depth := 1; len(frontier) > 0; depth++ {
		var next []int
		for _, s := range frontier {
			for _, t := range letters {
				m := 0
				for x := s; x != 0; x &= x - 1 {
					i := 0
					for y := x & -x; y > 1; y >>= 1 {
						i++
					}
					m |= 1 << t[i]
				}
				if m&(m-1) == 0 {
					return depth, true
				}
				if seen[m] != cur {
					seen[m] = cur
					next = append(next, m)
				}
			}
		}
		frontier = next
	}
	return 0, false
}

func main() {
	src := os.Args[1]
	outDir := os.Getenv("OUT_DIR")
	if outDir == "" {
		outDir = "output"
	}
	evals, seed := 60000, int64(1)
	fmt.Sscan(os.Args[2], &evals)
	fmt.Sscan(os.Args[3], &seed)
	var obj struct {
		N  int   `json:"n"`
		A  []int `json:"a"`
		B  []int `json:"b"`
		RT int   `json:"rt"`
	}
	data, err := os.ReadFile(src)
	if err != nil {
		panic(err)
	}
	if err := json.Unmarshal(data, &obj); err != nil || obj.N == 0 {
		panic("bad start object")
	}
	N := obj.N
	letters := [][]int{append([]int{}, obj.A...), append([]int{}, obj.B...)}
	rng := rand.New(rand.NewSource(seed))
	// the criterion needs a SINK: find the saved sink and hold it fixed for both letters
	sink := -1
	for q := 0; q < N; q++ {
		if letters[0][q] == q && letters[1][q] == q {
			sink = q
		}
	}
	if sink < 0 {
		panic("start object has no sink; the criterion requires one")
	}
	fmt.Printf("sink held fixed: state %d\n", sink)
	seen := make([]int32, 1<<N)
	var stamp int32
	cur, ok := rt(letters, N, seen, &stamp)
	if !ok {
		panic("start not synchronizing")
	}
	fmt.Printf("start rt=%d (saved %d) evals=%d seed=%d\n", cur, obj.RT, evals, seed)
	best := cur
	bestL := [][]int{append([]int{}, letters[0]...), append([]int{}, letters[1]...)}
	t0 := 8.0
	for it := 0; it < evals; it++ {
		temp := t0 * math.Pow(0.15/t0, float64(it)/float64(evals))
		li, q := rng.Intn(2), rng.Intn(N)
		if q == sink {
			continue
		}
		old := letters[li][q]
		letters[li][q] = rng.Intn(N)
		val, ok := rt(letters, N, seen, &stamp)
		if !ok {
			val = -1
		}
		d := val - cur
		if d >= 0 || rng.Float64() < math.Exp(float64(d)/math.Max(temp, 1e-9)) {
			cur = val
			if val > best {
				best = val
				bestL = [][]int{append([]int{}, letters[0]...), append([]int{}, letters[1]...)}
				fmt.Printf("it=%d new best=%d\n", it, best)
			}
		} else {
			letters[li][q] = old
		}
	}
	fmt.Printf("RESULT seed=%d evals=%d best_after_sa=%d\n", seed, evals, best)
	// complete 2-opt over single-transition pairs of the best
	letters = bestL
	cur = best
	pairs := 0
	for li1 := 0; li1 < 2; li1++ {
		for q1 := 0; q1 < N; q1++ {
			if q1 == sink {
				continue
			}
			for li2 := li1; li2 < 2; li2++ {
				for q2 := 0; q2 < N; q2++ {
					if q2 == sink {
						continue
					}
					if li2 == li1 && q2 <= q1 {
						continue
					}
					pairs++
					o1, o2 := letters[li1][q1], letters[li2][q2]
					for x1 := 0; x1 < N; x1++ {
						if x1 == o1 {
							continue
						}
						letters[li1][q1] = x1
						for x2 := 0; x2 < N; x2++ {
							if x2 == o2 {
								continue
							}
							letters[li2][q2] = x2
							v, ok := rt(letters, N, seen, &stamp)
							_ = ok
							if v > cur {
								fmt.Printf("2-opt improvement %d -> %d at (%d,%d)=%d (%d,%d)=%d\n", cur, v, li1, q1, x1, li2, q2, x2)
								cur = v
								bestL = [][]int{append([]int{}, letters[0]...), append([]int{}, letters[1]...)}
							}
						}
						letters[li2][q2] = o2
					}
					letters[li1][q1] = o1
				}
			}
		}
	}
	fmt.Printf("2-opt over %d pairs: final=%d\n", pairs, cur)
	out, _ := json.Marshal(map[string]any{"n": N, "a": bestL[0], "b": bestL[1], "rt": cur, "seed": seed, "evals": evals, "method": "long SA from saved start + complete 2-opt"})
	os.WriteFile(fmt.Sprintf("%s/n17_longsa_seed%d_%d.json", outDir, seed, cur), out, 0644)
}
