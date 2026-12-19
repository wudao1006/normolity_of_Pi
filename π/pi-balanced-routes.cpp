// Read exactly 2^24 fractional decimal digits, with no newline.
// Build: g++ -O3 -march=native -std=c++20 pi-balanced-routes.cpp -o /tmp/pi-balanced-routes
#include <algorithm>
#include <array>
#include <bit>
#include <bitset>
#include <chrono>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;

constexpr unsigned length = 1u << 24, stride = 64, starts = 16;
constexpr unsigned full = (1u << 10) - 1;
constexpr unsigned shortest = 13, longest = 15;
static_assert(length % stride == 0 && starts + longest + 1 <= stride);

using Digits = vector<unsigned char>;
using Matrix = array<uint16_t, 10>;  // column b, bit a: pair (a,b) occurs
using Profile = array<unsigned, 11>;

static void require(bool ok, const char *msg) {
    if (!ok) throw runtime_error(msg);
}

static Digits readDigits() {
    Digits d(length);
    cin.read(reinterpret_cast<char *>(d.data()), length);
    require(cin.gcount() == length && cin.peek() == EOF && !cin.bad(),
            "expected exactly 16777216 bytes (no 3., spaces or newline)");
    for (auto &v : d) {
        require('0' <= v && v <= '9', "not a decimal digit");
        v -= '0';
    }
    return d;
}

static string ones(unsigned mask) {
    string s;
    for (unsigned a = 0; a < 10; ++a)
        if ((mask >> a) & 1) s += char('0' + a);
    return s;
}

static void build(const Digits &d, unsigned mask, unsigned k, vector<Matrix> &tables) {
    fill(tables.begin(), tables.end(), Matrix{});
    const unsigned low = (1u << k) - 1;
    for (unsigned base = 0; base < length; base += stride) {
        unsigned word = 0;
        for (unsigned j = 1; j < k; ++j)
            word = 2 * word + ((mask >> d[base+j]) & 1);
        for (unsigned i = base; i < base + starts; ++i) {
            word = (2 * word + ((mask >> d[i+k]) & 1)) & low;
            tables[word][d[i+k+1]] |= uint16_t(1u << d[i]);
        }
    }
}

// Extend a set of columns only while at least one row is missing from all of them.
static void extend(const Matrix &m, Profile &h, unsigned next = 0,
                   unsigned r = 0, unsigned missing = full) {
    for (unsigned b = next; b < 10; ++b) {
        unsigned left = missing & ~unsigned(m[b]);
        if (!left) continue;
        h[r+1] = max(h[r+1], unsigned(popcount(left)));
        extend(m, h, b+1, r+1, left);
    }
}

// Independent pass: no rolling state; read each middle word from right to left.
template<class Visit>
static void literal(const Digits &d, unsigned mask, unsigned k, Visit visit) {
    for (unsigned i = 0; i < length; ++i) {
        if (i % stride >= starts) continue;
        unsigned word = 0;
        for (unsigned j = 0; j < k; ++j)
            word |= ((mask >> d[i+k-j]) & 1u) << j;
        visit(word, d[i], d[i+k+1], i+1);
    }
}

static void audit(const Digits &d, unsigned mask, unsigned k,
                  const vector<Matrix> &tables, const Profile &h) {
    vector<Matrix> direct(tables.size());
    literal(d, mask, k, [&](unsigned word, unsigned a, unsigned b, unsigned) {
        direct[word][b] |= uint16_t(1u << a);
    });
    require(direct == tables, "endpoint matrix mismatch");

    // Enumerate all nonempty column subsets, including those pruned by extend().
    Profile check{};
    array<unsigned, 1u << 10> covered{};
    for (const Matrix &m : direct) {
        for (unsigned s = 1; s <= full; ++s) {
            covered[s] = covered[s & (s-1)] | m[countr_zero(s)];
            unsigned &v = check[popcount(s)];
            v = max(v, 10u - popcount(covered[s]));
        }
    }
    require(check == h, "empty rectangle profile mismatch");
}

static void run(const Digits &d, unsigned k, bool verify) {
    vector<Matrix> tables(1u << k);
    Profile worst{};
    unsigned minimum = 101, minMask = 0, minWord = 0, splits = 0;
    uint64_t total = 0;
    for (unsigned mask = 0; mask <= full; mask += 2) {
        if (popcount(mask) != 5) continue;  // fix f(0) = 0
        ++splits;
        build(d, mask, k, tables);
        Profile h{};
        for (unsigned word = 0; word < tables.size(); ++word) {
            const Matrix &m = tables[word];
            unsigned pairs = 0;
            for (auto col : m) pairs += popcount(col);
            total += pairs;
            if (pairs < minimum) {
                minimum = pairs;
                minMask = mask;
                minWord = word;
            }
            extend(m, h);
        }
        if (verify) audit(d, mask, k, tables, h);
        for (unsigned r = 1; r <= 10; ++r) worst[r] = max(worst[r], h[r]);
    }
    require(splits == 126, "wrong number of balanced splits");
    cout << "k=" << k << " tables=" << splits*tables.size()
         << " total_pairs=" << total << " min_pairs=" << minimum
         << " ones=" << ones(minMask) << " bits=" << bitset<longest>(minWord).to_string().substr(longest-k)
         << "\nH:";
    for (unsigned r = 1; r <= 10; ++r) cout << ' ' << worst[r];
    cout << endl;
}

static void show(const Digits &d, const string &group, const string &bits) {
    unsigned mask = 0;
    for (char c : group) {
        require('0' <= c && c <= '9', "invalid digit in group");
        mask |= 1u << (c-'0');
    }
    require(group.size() == 5 && popcount(mask) == 5, "need five distinct digits");
    require(shortest <= bits.size() && bits.size() <= longest &&
            bits.find_first_not_of("01") == string::npos, "need 13, 14 or 15 bits");
    const unsigned target = stoul(bits, nullptr, 2);
    array<array<unsigned, 10>, 10> first{};
    literal(d, mask, bits.size(), [&](unsigned w, unsigned a, unsigned b, unsigned start) {
        if (w == target && !first[a][b]) first[a][b] = start;
    });
    cout << "first sampled starts (0 = absent)\na\\b";
    for (unsigned b = 0; b < 10; ++b) cout << setw(10) << b;
    unsigned count = 0;
    for (unsigned a = 0; a < 10; ++a) {
        cout << '\n' << setw(3) << a;
        for (unsigned pos : first[a]) {
            cout << setw(10) << pos;
            count += pos != 0;
        }
    }
    cout << "\npairs=" << count << '\n';
}

int main(int argc, char **argv) try {
    ios::sync_with_stdio(false);
    const bool verify = argc == 2 && string(argv[1]) == "--audit";
    const bool table = argc == 4 && string(argv[1]) == "--table";
    require(argc == 1 || verify || table, "usage: pi-balanced-routes [--audit | --table ONES BITS]");
    const Digits d = readDigits();
    auto start = chrono::steady_clock::now();
    if (table) {
        show(d, argv[2], argv[3]);
    } else {
        cout << "digits=" << length << " starts=" << length/stride*starts << '\n';
        for (unsigned k = shortest; k <= longest; ++k) run(d, k, verify);
        if (verify) cout << "audit: all matrices and profiles agree\n";
    }
    cerr << "after input: " << chrono::duration<double>(chrono::steady_clock::now()-start).count()
         << " s\n";
    return 0;
} catch (const exception &e) {
    cerr << e.what() << '\n';
    return 1;
}
