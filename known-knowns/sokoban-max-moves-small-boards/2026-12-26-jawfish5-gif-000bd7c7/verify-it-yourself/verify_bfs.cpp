// verify_bfs.cpp -- independent Sokoban checker (C++17, standard library only).
//
// Usage:  verify_bfs <board.sok> <solution.txt> <claim.txt>
//
// Checks, from the definition of the game:
//   * the board uses only standard XSB characters and has exactly one player;
//   * boxes (on floor or on goal) equal goals (empty, under the player, under a box), and there is at least one;
//   * the floor is one connected component and is enclosed by walls (the player region never reaches the
//     outside), and every box and goal lies in that component;
//   * spaces = every non-wall square of that component, including those under the player, boxes and goals;
//   * claim.txt names exactly this cell (boxes, spaces) and a claimed optimal move count;
//   * solution.txt is one line over the LURD alphabet (lowercase = walk, uppercase = push), replays legally
//     under the standard rules (one box pushed at a time, no pulling, no walking through walls or boxes) and
//     ends with every box on a goal;
//   * a complete breadth-first search over (player square, sorted box set) states, counting player steps,
//     finds a minimum exactly equal to the claimed count, and the solution has exactly that many moves;
//   * the claimed count is strictly greater than the archive value recorded in claim.txt.
//
// Exit status: 0 = accepted, 1 = mathematical rejection (a line "REJECT: ..."), 2 = usage or I/O error.
#include <algorithm>
#include <cctype>
#include <fstream>
#include <iostream>
#include <map>
#include <queue>
#include <sstream>
#include <string>
#include <vector>

using namespace std;

static const int DX[4] = {0, 0, -1, 1};   // u d l r
static const int DY[4] = {-1, 1, 0, 0};

static int reject(const string &msg) {
    cout << "REJECT: " << msg << "\n";
    return 1;
}

static bool read_lines(const string &path, vector<string> &out) {
    ifstream f(path, ios::binary);
    if (!f) return false;
    string line;
    while (getline(f, line)) {
        if (!line.empty() && line.back() == '\r') line.pop_back();
        out.push_back(line);
    }
    return true;
}

static string trim(const string &s) {
    size_t a = 0, b = s.size();
    while (a < b && isspace((unsigned char)s[a])) a++;
    while (b > a && isspace((unsigned char)s[b - 1])) b--;
    return s.substr(a, b - a);
}

static bool parse_uint(const string &s, long &v) {
    if (s.empty() || s.size() > 9) return false;
    for (char c : s) if (c < '0' || c > '9') return false;
    v = stol(s);
    return true;
}

int main(int argc, char **argv) {
    if (argc != 4) {
        cerr << "usage: verify_bfs <board.sok> <solution.txt> <claim.txt>\n";
        return 2;
    }
    vector<string> board, sol_lines, claim_lines;
    if (!read_lines(argv[1], board)) { cerr << "cannot read board file\n"; return 2; }
    if (!read_lines(argv[2], sol_lines)) { cerr << "cannot read solution file\n"; return 2; }
    if (!read_lines(argv[3], claim_lines)) { cerr << "cannot read claim file\n"; return 2; }

    // ---- claim ----
    map<string, string> claim;
    for (string &l : claim_lines) {
        string t = trim(l);
        if (t.empty() || t[0] == '#') continue;
        size_t c = t.find(':');
        if (c == string::npos) return reject("claim.txt line is not 'key: value': " + t);
        claim[trim(t.substr(0, c))] = trim(t.substr(c + 1));
    }
    long cK = -1, cS = -1, cM = -1, cA = -1;
    const char *keys[4] = {"boxes", "spaces", "optimal_moves", "archive_italic_moves"};
    long *dst[4] = {&cK, &cS, &cM, &cA};
    for (int i = 0; i < 4; i++) {
        auto it = claim.find(keys[i]);
        if (it == claim.end() || !parse_uint(it->second, *dst[i]))
            return reject(string("claim.txt lacks a non-negative integer '") + keys[i] + "'");
    }

    // ---- board ----
    while (!board.empty() && trim(board.back()).empty()) board.pop_back();
    int H = (int)board.size(), W = 0;
    for (auto &l : board) W = max(W, (int)l.size());
    if (H == 0 || W == 0) return reject("board is empty");
    for (auto &l : board) l.resize(W, ' ');
    int px = -1, py = -1, players = 0, boxes = 0, goals = 0;
    for (int y = 0; y < H; y++)
        for (int x = 0; x < W; x++) {
            char ch = board[y][x];
            if (string("# @+$*.").find(ch) == string::npos) {
                string shown = (ch == '\t') ? string("tab") : string("'") + ch + "'";
                return reject("invalid board character " + shown + " at row " + to_string(y + 1) + ", column " + to_string(x + 1));
            }
            if (ch == '@' || ch == '+') { px = x; py = y; players++; }
            if (ch == '$' || ch == '*') boxes++;
            if (ch == '.' || ch == '+' || ch == '*') goals++;
        }
    if (players != 1) return reject("player count " + to_string(players) + " is not 1");
    if (boxes == 0) return reject("board has no boxes");
    if (boxes != goals) return reject("box count " + to_string(boxes) + " differs from goal count " + to_string(goals));

    // Flood fill over non-wall squares from the player; leaving the grid means a leak.
    vector<vector<int>> id(H, vector<int>(W, -1));
    vector<pair<int, int>> cell;  // id -> (x, y)
    queue<pair<int, int>> fq;
    id[py][px] = 0;
    cell.push_back({px, py});
    fq.push({px, py});
    vector<int> b0, gl;
    while (!fq.empty()) {
        auto [x, y] = fq.front();
        fq.pop();
        char ch = board[y][x];
        if (ch == '$' || ch == '*') b0.push_back(id[y][x]);
        if (ch == '.' || ch == '+' || ch == '*') gl.push_back(id[y][x]);
        for (int d = 0; d < 4; d++) {
            int nx = x + DX[d], ny = y + DY[d];
            if (nx < 0 || ny < 0 || nx >= W || ny >= H)
                return reject("floor is not enclosed: the player region reaches the outside from row " + to_string(y + 1) + ", column " + to_string(x + 1));
            if (board[ny][nx] != '#' && id[ny][nx] < 0) {
                id[ny][nx] = (int)cell.size();
                cell.push_back({nx, ny});
                fq.push({nx, ny});
            }
        }
    }
    if ((int)b0.size() != boxes || (int)gl.size() != goals)
        return reject("a box or goal lies outside the player's floor component");
    int S = (int)cell.size();
    sort(b0.begin(), b0.end());
    sort(gl.begin(), gl.end());

    if (boxes != cK) return reject("board has " + to_string(boxes) + " boxes, claim says " + to_string(cK));
    if (S != cS) return reject("board has " + to_string(S) + " spaces, claim says " + to_string(cS));

    // ---- solution replay ----
    if (sol_lines.size() != 1) return reject("solution.txt must hold exactly one line, found " + to_string(sol_lines.size()));
    const string sol = sol_lines[0];
    auto dir_of = [](char ch, bool &push) -> int {
        string lo = "udlr", up = "UDLR";
        size_t a = lo.find(ch);
        if (a != string::npos) { push = false; return (int)a; }
        size_t b = up.find(ch);
        if (b != string::npos) { push = true; return (int)b; }
        return -1;
    };
    for (size_t i = 0; i < sol.size(); i++) {
        bool p;
        if (dir_of(sol[i], p) < 0)
            return reject("illegal move character '" + string(1, sol[i]) + "' at position " + to_string(i + 1));
    }
    if ((long)sol.size() != cM)
        return reject("solution length " + to_string(sol.size()) + " differs from claimed optimal_moves " + to_string(cM));

    // occupancy on the grid: 0 empty floor, 1 box; walls are checked on the board
    vector<vector<char>> occ(H, vector<char>(W, 0));
    for (int b : b0) occ[cell[b].second][cell[b].first] = 1;
    int rx = px, ry = py, pushes = 0;
    for (size_t i = 0; i < sol.size(); i++) {
        bool push;
        int d = dir_of(sol[i], push);
        int nx = rx + DX[d], ny = ry + DY[d];
        string at = " at move " + to_string(i + 1) + " ('" + string(1, sol[i]) + "')";
        if (board[ny][nx] == '#') return reject("solution walks into a wall" + at);
        if (push) {
            if (!occ[ny][nx]) return reject("solution pushes where there is no box" + at);
            int bx = nx + DX[d], by = ny + DY[d];
            if (board[by][bx] == '#') return reject("solution pushes a box into a wall" + at);
            if (occ[by][bx]) return reject("solution pushes a box into another box" + at);
            occ[ny][nx] = 0;
            occ[by][bx] = 1;
            pushes++;
        } else if (occ[ny][nx]) {
            return reject("solution walks into a box without pushing" + at);
        }
        rx = nx;
        ry = ny;
    }
    vector<int> bend;
    for (int y = 0; y < H; y++)
        for (int x = 0; x < W; x++)
            if (occ[y][x]) bend.push_back(id[y][x]);
    sort(bend.begin(), bend.end());
    if (bend != gl) return reject("solution of " + to_string(sol.size()) + " moves does not end with every box on a goal");

    // ---- complete BFS, player steps ----
    using St = pair<int, vector<int>>;
    map<St, int> dist;
    queue<St> q;
    St start{id[py][px], b0};
    dist[start] = 0;
    q.push(start);
    int opt = (b0 == gl) ? 0 : -1;
    while (!q.empty() && opt < 0) {
        St cur = q.front();
        q.pop();
        int dd = dist[cur];
        auto [cx, cy] = cell[cur.first];
        for (int d = 0; d < 4; d++) {
            int nx = cx + DX[d], ny = cy + DY[d];
            if (nx < 0 || ny < 0 || nx >= W || ny >= H) continue;
            int np = id[ny][nx];
            if (np < 0) continue;
            vector<int> nb = cur.second;
            auto it = find(nb.begin(), nb.end(), np);
            if (it != nb.end()) {
                int bx = nx + DX[d], by = ny + DY[d];
                if (bx < 0 || by < 0 || bx >= W || by >= H) continue;
                int bp = id[by][bx];
                if (bp < 0 || find(nb.begin(), nb.end(), bp) != nb.end()) continue;
                *it = bp;
                sort(nb.begin(), nb.end());
            }
            St nxt{np, nb};
            if (dist.count(nxt)) continue;
            dist[nxt] = dd + 1;
            if (nb == gl) { opt = dd + 1; break; }
            q.push(nxt);
        }
    }
    if (opt < 0) return reject("board is unsolvable: complete BFS exhausted the state space");
    if (opt != cM)
        return reject("complete BFS minimum is " + to_string(opt) + " moves, claimed optimal_moves is " + to_string(cM));
    if (cM <= cA)
        return reject("claimed optimal_moves " + to_string(cM) + " is not strictly greater than the archive value " + to_string(cA));

    cout << "ACCEPT: boxes=" << boxes << " spaces=" << S << " enclosed=yes optimal_moves=" << opt
         << " solution_moves=" << sol.size() << " pushes=" << pushes << " states=" << dist.size()
         << " archive_italic_moves=" << cA << " margin=" << (cM - cA) << "\n";
    return 0;
}
