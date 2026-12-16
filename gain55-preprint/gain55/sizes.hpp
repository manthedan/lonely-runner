// Emit the integer totals before rounding. The worker pool checks the size
// labels, bounds and maxima. Both CPU paths call the same finite(n).
#pragma once
#include <cassert>
#include <cstdio>
#include <string>

template <typename Check> bool emit_rows(int argc, char **argv, int last, Check checked) {
  if (argc == 1)
    return false;
  assert(argc == 2);
  if (std::string(argv[1]) == "--continuous")
    return false;
  assert(std::string(argv[1]) == "--rows");
  int n, count = 0;
  while (std::scanf("%d", &n) == 1) {
    assert(9 <= n && n <= last);
    auto row = checked(n);
    std::printf("%d", n);
    for (auto value : row)
      std::printf(" %lld", (long long)value);
    std::puts("");
    ++count;
  }
  assert(count && std::feof(stdin) && !std::ferror(stdin));
  return true;
}
