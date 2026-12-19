// Search the complement of Hamming balls around all overlapping ten-digit windows.
// Build: g++ -std=c++20 -O3 -march=native pi-radius-search.cpp -o radius
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Word = uint64_t;
using Row = __uint128_t;

static void require(bool ok, const char *msg) {
    if (!ok) throw runtime_error(msg);
}

static unsigned power(unsigned base, int exponent) {
    unsigned result = 1;
    for (int i = 0; i < exponent; ++i) result *= base;
    return result;
}

// Compact the selected positions of a fixed-width word, including leading zeros.
static unsigned project(unsigned x, unsigned mask, unsigned base) {
    unsigned y = 0, scale = 1;
    for (; mask; mask >>= 1, x /= base) {
        if (mask & 1) {
            y += scale * (x % base);
            scale *= base;
        }
    }
    return y;
}

struct Projection {
    vector<unsigned> high, low;
    unsigned mask;

    Projection(unsigned m, unsigned base) : mask(m) {
        const unsigned factor = power(base, popcount(mask & 15u));
        for (unsigned x = 0; x < power(base, 4); ++x) {
            high.push_back(project(x, mask >> 4, base) * factor);
            low.push_back(project(x, mask & 15u, base));
        }
    }
};

// Split eight positions into 4+4 for indexing; the final two are bit numbers.
static vector<Word> uncovered(const string &digits, size_t end, unsigned base, int r) {
    const unsigned block = power(base, 4), size = base*base;
    const unsigned rows = power(base, 8-r);
    const Row full = (Row(1) << size) - 1;
    vector<Projection> indices;
    vector<vector<Row>> tables;
    for (unsigned mask = 0; mask < 256; ++mask) {
        if (popcount(mask) != 8-r) continue;
        auto &index = indices.emplace_back(mask, base);
        auto &table = tables.emplace_back(rows);
        unsigned prefix = 0, suffix = 0;
        for (size_t i = 0; i < end; ++i) {
            prefix = (prefix % (block*block/base))*base + suffix/base;
            suffix = (suffix % base)*base + digits[i]-'0';
            if (i >= 9) {
                const unsigned key = index.high[prefix/block] + index.low[prefix%block];
                table[key] |= Row(1) << suffix;
            }
        }
    }

    // Each remaining bit is a target not yet covered. Short-circuit empty rows.
    vector<Word> candidates;
    vector<const Row *> starts(indices.size());
    for (unsigned h = 0; h < block; ++h) {
        for (size_t i = 0; i < indices.size(); ++i)
            starts[i] = tables[i].data() + indices[i].high[h];
        for (unsigned l = 0; l < block; ++l) {
            Row left = full;
            for (size_t i = 0; i < indices.size() && left; ++i)
                left &= ~starts[i][indices[i].low[l]];
            while (left) {
                const uint64_t low = uint64_t(left);
                const unsigned bit = low ? countr_zero(low) : 64 + countr_zero(uint64_t(left >> 64));
                candidates.push_back((Word(h)*block+l)*size + bit);
                left &= left-1;
            }
        }
    }
    tables.clear();
    if (base == 10) cerr << "after " << indices.size() << " projections: "
                         << candidates.size() << " candidates\n";

    // Complete the other splits, including omissions among the two final digits.
    const unsigned half = power(base, 5);
    vector<uint64_t> bits((power(base, 10-r) + 63)/64);
    vector<unsigned> high(half), low(half);
    for (unsigned mask = 0; mask < 1024 && !candidates.empty(); ++mask) {
        if ((mask & 3) == 3 || popcount(mask) != 10-r) continue;
        const unsigned factor = power(base, popcount(mask & 31u));
        for (unsigned i = 0; i < half; ++i) {
            high[i] = project(i, mask >> 5, base) * factor;
            low[i] = project(i, mask & 31u, base);
        }
        fill(bits.begin(), bits.end(), 0);
        unsigned a = 0, b = 0;
        for (size_t i = 0; i < end; ++i) {
            a = (a % (half/base))*base + b/(half/base);
            b = (b % (half/base))*base + digits[i]-'0';
            if (i >= 9) {
                const unsigned key = high[a] + low[b];
                bits[key/64] |= uint64_t(1) << (key%64);
            }
        }
        erase_if(candidates, [&](Word w) {
            const unsigned key = high[w/half] + low[w%half];
            return (bits[key/64] >> (key%64)) & 1;
        });
    }
    return candidates;
}

static string unpack(Word x, unsigned base) {
    string s(10, '0');
    for (int i = 9; i >= 0; --i, x /= base) s[i] += x % base;
    return s;
}

static int distanceAt(const string &s, size_t pos, const string &target) {
    int d = 0;
    for (unsigned j = 0; j < 10; ++j) d += s[pos+j] != target[j];
    return d;
}

static Word pack(const string &s) {
    Word w = 0;
    for (char c : s) w = ((w << 4) | (c-'0')) & 0xffffffffffULL;
    return w;
}

struct Hit {
    Word target;
    size_t end;
};

static vector<Hit> finish(const string &s, size_t start, unsigned base, int r,
                          const vector<Word> &targets) {
    vector<Word> pool;
    for (Word x : targets) pool.push_back(pack(unpack(x, base)));
    vector<Hit> hits;
    Word window = pack(s.substr(start-9, 9));
    for (size_t i = start; i < s.size() && !pool.empty(); ++i) {
        window = ((window << 4) | (s[i]-'0')) & 0xffffffffffULL;
        erase_if(pool, [&](Word x) {
            Word t = window ^ x;
            t |= t >> 1;
            t |= t >> 2;
            if (popcount(t & 0x1111111111ULL) > r) return false;
            hits.push_back({x, i+1});
            return true;
        });
    }
    return hits;
}

static void audit() {
    for (unsigned base : {2u, 3u}) {
        string s = "31415926535897932384626433832795028841971";
        for (char &c : s) c = '0' + (c-'0')%base;
        for (unsigned end : {10u, 20u, 31u}) {
            for (int r : {2, 3, 4}) {
                vector<Word> brute;
                vector<Hit> expected;
                for (unsigned w = 0; w < power(base, 10); ++w) {
                    const string target = unpack(w, base);
                    size_t t = 10;
                    while (t <= s.size() && distanceAt(s, t-10, target) > r) ++t;
                    if (t > end) {
                        brute.push_back(w);
                        if (t <= s.size()) expected.push_back({pack(target), t});
                    }
                }
                auto result = uncovered(s, end, base, r);
                require(result == brute, "projection mismatch");
                auto hits = finish(s, end, base, r, result);
                sort(hits.begin(), hits.end(), [](Hit a, Hit b) {return a.target < b.target;});
                require(hits.size() == expected.size(), "hit count mismatch");
                for (size_t j = 0; j < hits.size(); ++j)
                    require(hits[j].target == expected[j].target && hits[j].end == expected[j].end,
                            "wrong first hit");
            }
        }
    }
    cerr << "18 exhaustive checks passed\n";
}

int main(int argc, char **argv) try {
    if (argc == 2 && string(argv[1]) == "--audit") {
        audit();
        return 0;
    }
    require(argc == 3, "usage: radius R INITIAL_LENGTH < digits | radius --audit");
    const int r = stoi(argv[1]);
    const size_t start = stoull(argv[2]);
    require(2 <= r && r <= 4 && start >= 10, "require 2 <= R <= 4 and at least ten digits");
    string s;
    cin >> s;
    require(s.size() > start && s.find_first_not_of("0123456789") == string::npos,
            "expected a longer fractional digit string");
    auto targets = uncovered(s, start, 10, r);
    cerr << "radius=" << r << " prefix=" << start << " uncovered=" << targets.size() << '\n';
    require(!targets.empty(), "shorten first stage to establish minimality");
    auto hits = finish(s, start, 10, r, targets);
    require(hits.size() == targets.size(), "increase available digits");
    const size_t last = hits.back().end;
    for (size_t i = 0; i < hits.size(); ++i) {
        auto [w, end] = hits[i];
        if (i+5 < hits.size() && end != last) continue;
        string target = unpack(w, 16);
        cout << target << " end=" << end << " window=" << s.substr(end-10, 10)
             << " distance=" << distanceAt(s, end-10, target);
        if (end == last) {
            int prior = 10;
            for (size_t j = 0; j+10 < end; ++j) prior = min(prior, distanceAt(s, j, target));
            require(prior > r && distanceAt(s, end-10, target) <= r, "minimality mismatch");
            cout << " previous_min=" << prior;
        }
        cout << '\n';
    }
} catch (const exception &e) {
    cerr << e.what() << '\n';
    return 1;
}
