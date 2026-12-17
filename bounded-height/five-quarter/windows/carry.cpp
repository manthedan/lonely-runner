// Exact base-five scan for the two seven-term polynomial obstructions.
#ifdef NDEBUG
#error This verifier requires assertions
#endif
#include <array>
#include <cassert>
#include <cstddef>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <utility>
#include <vector>

namespace {
using Digits = std::array<int, 4>;
constexpr int letters = 625;

Digits unpack(int code) {
  Digits digits{};
  for (int &d : digits) {
    d = code % 5;
    code /= 5;
  }
  assert(code == 0);
  return digits;
}

// A homogeneous vector of degree d uses indices 0 through d
// for the coefficients of X^i Y^(d-i).
using Vector = std::array<unsigned char, 7>;
using Degree = std::array<Vector, 7>;
struct Space {
  std::array<Degree, 7> rows{};
  bool operator<(const Space &other) const { return rows < other.rows; }
  bool constant() const { return rows[0][0][0] != 0; }

  void add(int d, Vector v) {
    constexpr int inv[] = {0, 1, 3, 2, 4};
    assert(0 <= d && d < 7);
    auto &basis = rows[d];
    // Pivot i, if present, occupies row i.
    for (int i = 0; i <= d; i++)
      if (v[i] && basis[i][i]) {
        int k = 5 - v[i];
        for (int j = i; j <= d; j++)
          v[j] = (v[j] + k * basis[i][j]) % 5;
      }
    int pivot = 0;
    while (pivot <= d && !v[pivot])
      pivot++;
    if (pivot > d)
      return;
    int factor = inv[v[pivot]];
    for (int i = pivot; i <= d; i++)
      v[i] = v[i] * factor % 5;
    for (int i = 0; i < pivot; i++)
      if (basis[i][pivot]) {
        int k = 5 - basis[i][pivot];
        for (int j = pivot; j <= d; j++)
          basis[i][j] = (basis[i][j] + k * v[j]) % 5;
      }
    basis[pivot] = v;
  }
};

struct Machine {
  std::array<std::vector<int>, letters> factor;
  std::vector<Space> spaces;
  std::map<Space, int> index;
  std::vector<std::array<int, letters>> transitions;

  int number(const Space &s) {
    auto [it, added] = index.emplace(s, int(spaces.size()));
    if (added) {
      spaces.push_back(s);
      transitions.emplace_back();
      transitions.back().fill(-1);
    }
    return it->second;
  }

  // A slope zero is the single offset zero. Every other slope
  // occurs twice in the specified window.
  explicit Machine(Digits slopes) {
    Space initial;
    initial.add(0, Vector{1});
    assert(number(initial) == 0);
    for (int code = 0; code < letters; code++) {
      Digits digits = unpack(code);
      auto &p = factor[code];
      p.push_back(1);
      for (int i = 0; i < 4; i++) {
        int slope = slopes[i];
        int exponent = digits[i] * (slope == 0 ? 1 : 2);
        for (int j = 0; j < exponent; j++) {
          p.push_back(0);
          for (int k = int(p.size()) - 1; k >= 0; k--)
            p[k] = (slope * p[k] + (k ? p[k - 1] : 0)) % 5;
        }
      }
      assert(p.size() <= 29);
    }
  }

  int step(int id, int code) {
    if (transitions[id][code] >= 0)
      return transitions[id][code];
    const auto &p = factor[code];
    const auto &rows = spaces[id].rows;
    Space next;
    for (int d = 0; d <= 6; d++)
      for (int i = 0; i <= d; i++)
        if (rows[d][i][i]) {
          const auto &v = rows[d][i];
          std::array<int, 35> product{};
          int total = d + int(p.size()) - 1;
          for (int j = 0; j <= d; j++)
            for (int k = 0; k < int(p.size()); k++)
              product[j + k] += v[j] * p[k];
          for (int r = 0; r <= 4 && r <= total; r++) {
            Vector part{};
            // The Y exponent has residue total-r. Thus the
            // X residue alone selects a homogeneous component.
            for (int j = r; j <= total; j += 5)
              part[j / 5] = product[j] % 5;
            next.add((total - r) / 5, part);
            // With the constant in the span, it suffices to
            // retain that factor alone at all later digits.
            if (next.constant())
              return transitions[id][code] = 0;
          }
        }
    int answer = number(next);
    transitions[id][code] = answer;
    return answer;
  }
};

using State = std::array<int, 3>;
} // namespace

int main() {
  Machine one({4, 0, 1, 2}), two({4, 2, 0, 3});
  const std::set<std::string> target{"0030", "0111", "0031", "0040",
                                     "0121", "0130", "1030", "1111"};
  std::set<State> reached{{0, 0, 0}};
  std::vector<State> queue{{0, 0, 0}};
  std::size_t checks = 0;
  for (std::size_t k = 0; k < queue.size(); k++) {
    auto [carry, a, b] = queue[k];
    for (int code = 0; code < letters; code++) {
      Digits f = unpack(code);
      int total = carry;
      for (int d : f)
        total += d;
      int x = one.step(a, code);
      int y = two.step(b, code);
      if (total < 5) {
        std::string word;
        for (int d : f)
          word += char('0' + d);
        if (target.count(word)) {
          assert(x == 0 || y == 0);
          checks++;
        }
      }
      State next{total / 5, x, y};
      if (reached.insert(next).second)
        queue.push_back(next);
    }
  }
  std::cout << reached.size() << " states, " << checks << " final tests.\n";
}
