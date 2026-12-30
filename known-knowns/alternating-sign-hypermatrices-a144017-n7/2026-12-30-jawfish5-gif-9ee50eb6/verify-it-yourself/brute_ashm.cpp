// brute_ashm.cpp: independent definition-level count of n x n x n alternating sign hypermatrices
// for small n, with no dynamic programming over partial-sum states and no symmetry reduction.
//
// Definition used: an n x n x n array over {-1, 0, +1} whose nonzero entries alternate in sign,
// starting and ending with +1, along every line in all three directions.
//
// 1. Every n x n alternating sign matrix (ASM) is generated row by row.
// 2. Every ordered n-tuple of ASMs (the horizontal slices) is enumerated, and every completed
//    array is checked literally: all 3 n^2 lines (rows and columns of each horizontal slice,
//    and the vertical lines) are tested against the alternating-sign condition above.
// 3. For n = 1 and n = 2 every one of the 3^(n^3) arrays over {-1, 0, +1} is also scanned.
//
// Usage: brute_ashm [max_n]   (default max_n = 5; max_n must be <= 5)
// Last line: BRUTE: OK if every count equals the OEIS A144017 term, otherwise BRUTE: FAIL.
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;

static int N;
typedef vector<int> Mat; // n*n entries, row-major

// literal alternating-sign test of one line
static bool alt_line(const vector<int>& line) {
    int expect = 1, last = 0;
    for (int v : line) {
        if (v < -1 || v > 1) return false;
        if (v != 0) {
            if (v != expect) return false;
            last = v;
            expect = -expect;
        }
    }
    return last == 1;
}

static vector<Mat> asms;
static Mat cur;

static void gen_rows(int r, vector<int>& colsum) {
    if (r == N) {
        for (int c = 0; c < N; ++c) if (colsum[c] != 1) return;
        asms.push_back(cur);
        return;
    }
    // enumerate rows whose nonzero entries alternate, start and end with +1
    vector<int> row(N, 0);
    // iterative enumeration over all 3^N rows, filtered literally
    long long total = 1;
    for (int i = 0; i < N; ++i) total *= 3;
    for (long long code = 0; code < total; ++code) {
        long long x = code;
        for (int c = 0; c < N; ++c) { row[c] = (int)(x % 3) - 1; x /= 3; }
        if (!alt_line(row)) continue;
        bool ok = true;
        for (int c = 0; c < N; ++c) {
            int s = colsum[c] + row[c];
            if (s < 0 || s > 1) { ok = false; break; }
            if (r == N - 1 && s != 1) { ok = false; break; }
        }
        if (!ok) continue;
        for (int c = 0; c < N; ++c) { cur[r * N + c] = row[c]; colsum[c] += row[c]; }
        gen_rows(r + 1, colsum);
        for (int c = 0; c < N; ++c) colsum[c] -= row[c];
    }
}

// literal check of all 3 n^2 lines of the array A[z][r][c]
static bool literal_ashm(const vector<Mat>& A) {
    vector<int> line(N);
    for (int z = 0; z < N; ++z) {
        for (int r = 0; r < N; ++r) {
            for (int c = 0; c < N; ++c) line[c] = A[z][r * N + c];
            if (!alt_line(line)) return false;
        }
        for (int c = 0; c < N; ++c) {
            for (int r = 0; r < N; ++r) line[r] = A[z][r * N + c];
            if (!alt_line(line)) return false;
        }
    }
    for (int r = 0; r < N; ++r)
        for (int c = 0; c < N; ++c) {
            for (int z = 0; z < N; ++z) line[z] = A[z][r * N + c];
            if (!alt_line(line)) return false;
        }
    return true;
}

static long long count_tuples;
static long long count_valid;

// Enumerate ordered n-tuples of ASMs (horizontal slices). A tuple is abandoned as soon as a
// vertical partial sum leaves {0, 1}: such a tuple has a vertical line whose partial sums leave
// {0, 1}, so that line cannot alternate. Every tuple that survives is checked literally.
static void tuples(int z, vector<Mat>& chosen, vector<int>& psum) {
    if (z == N) {
        ++count_tuples;
        if (literal_ashm(chosen)) ++count_valid;
        return;
    }
    for (const Mat& m : asms) {
        bool ok = true;
        for (int k = 0; k < N * N; ++k) {
            int s = psum[k] + m[k];
            if (s < 0 || s > 1) { ok = false; break; }
            if (z == N - 1 && s != 1) { ok = false; break; }
        }
        if (!ok) continue;
        for (int k = 0; k < N * N; ++k) psum[k] += m[k];
        chosen.push_back(m);
        tuples(z + 1, chosen, psum);
        chosen.pop_back();
        for (int k = 0; k < N * N; ++k) psum[k] -= m[k];
    }
}

static long long exhaustive(int n) {
    int cells = n * n * n;
    long long total = 1;
    for (int i = 0; i < cells; ++i) total *= 3;
    long long cnt = 0;
    vector<Mat> A(n, Mat(n * n));
    for (long long code = 0; code < total; ++code) {
        long long x = code;
        for (int k = 0; k < cells; ++k) { A[k / (n * n)][(k / n) % n * n + k % n] = (int)(x % 3) - 1; x /= 3; }
        N = n;
        if (literal_ashm(A)) ++cnt;
    }
    return cnt;
}

int main(int argc, char** argv) {
    int max_n = argc > 1 ? atoi(argv[1]) : 5;
    if (max_n < 0 || max_n > 5) { printf("max_n must be between 0 and 5\nBRUTE: FAIL\n"); return 1; }
    const long long known[] = {1, 1, 2, 14, 924, 852960};
    bool ok = true;
    printf("exhaustive scan of all 3^(n^3) arrays:\n");
    for (int n = 1; n <= 2 && n <= max_n; ++n) {
        long long e = exhaustive(n);
        printf("  n=%d: %lld (OEIS %lld) %s\n", n, e, known[n], e == known[n] ? "match" : "MISMATCH");
        if (e != known[n]) ok = false;
    }
    printf("ordered tuples of ASMs whose vertical partial sums stay in {0, 1}, each surviving array checked literally on all 3 n^2 lines:\n");
    printf("  n=0: 1 (empty array convention) (OEIS 1) %s\n", known[0] == 1 ? "match" : "MISMATCH");
    for (int n = 1; n <= max_n; ++n) {
        N = n;
        asms.clear();
        cur.assign(n * n, 0);
        vector<int> colsum(n, 0);
        gen_rows(0, colsum);
        count_tuples = 0; count_valid = 0;
        vector<Mat> chosen;
        vector<int> psum(n * n, 0);
        tuples(0, chosen, psum);
        printf("  n=%d: ASMs=%zu tuples=%lld a(%d) = %lld (OEIS %lld) %s\n", n, asms.size(), count_tuples, n,
               count_valid, known[n], count_valid == known[n] ? "match" : "MISMATCH");
        if (count_valid != known[n]) ok = false;
    }
    printf(ok ? "BRUTE: OK\n" : "BRUTE: FAIL\n");
    return ok ? 0 : 1;
}
