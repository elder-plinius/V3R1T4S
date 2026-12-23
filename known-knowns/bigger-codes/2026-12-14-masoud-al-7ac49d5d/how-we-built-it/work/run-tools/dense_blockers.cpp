#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <vector>

using Word = uint32_t;

template <typename Visit>
void visit_faces(Word word, Word remaining, unsigned deleted, const Visit& visit) {
    if (!deleted) {
        visit(word);
        return;
    }
    while (remaining) {
        const Word bit = remaining & -remaining;
        remaining ^= bit;
        visit_faces(word ^ bit, remaining, deleted - 1, visit);
    }
}

// Incumbent and candidate arrays are separate. Zero marks a face that no
// frozen incumbent owns. The result stores one-based frozen-incumbent IDs.
extern "C" int fill_blockers(unsigned n, unsigned deleted, unsigned workers,
                             const Word* frozen, size_t frozen_count,
                             const Word* candidates, size_t candidate_count,
                             uint16_t* ids, uint16_t* counts, unsigned stride) {
    if (!workers || n > 28 || deleted > 3 || frozen_count >= UINT16_MAX || stride > 4096)
        return 2;
    std::vector<uint16_t> owner(size_t{1} << n);
    for (size_t index = 0; index < frozen_count; ++index) {
        const Word word = frozen[index];
        if (word >= owner.size()) return 2;
        bool conflict = false;
        visit_faces(word, word, deleted, [&](Word face) {
            conflict |= owner[face] != 0;
            owner[face] = static_cast<uint16_t>(index + 1);
        });
        if (conflict) return 3;
    }
    int invalid = 0;
    #pragma omp parallel for num_threads(workers) schedule(static) reduction(|:invalid)
    for (size_t index = 0; index < candidate_count; ++index) {
        const Word word = candidates[index];
        if (word >= owner.size()) {
            invalid = 1;
            continue;
        }
        uint16_t* begin = ids + stride * index;
        uint16_t* end = begin;
        visit_faces(word, word, deleted, [&](Word face) {
            const auto owner_id = owner[face];
            if (!owner_id) return;
            if (end - begin == stride) {
                invalid = 1;
                return;
            }
            *end++ = owner_id;
        });
        std::sort(begin, end);
        counts[index] = static_cast<uint16_t>(std::unique(begin, end) - begin);
    }
    return invalid ? 2 : 0;
}
