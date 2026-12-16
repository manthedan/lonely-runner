// Optional accelerator for the finite sums in (20a,b). Each output line
// is n, five unrounded mixed sums and the unrounded low numerator.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <vector>
#include <cuda_runtime.h>
#ifdef NDEBUG
#error "assertions required"
#endif
using I = long long;
using Sum = unsigned long long;
#include <lattice_profiles.hpp>

constexpr int first = 9, last = 2215, width = 2800, count = last - first + 1;
constexpr int p = 211, threads = 256, items = (width + threads - 1) / threads;
constexpr int price = 25 * p;
static_assert(4 * (200 * last) / (3 * p) <= width);
static_assert(U == 100000 && sizeof(F) == 17 * sizeof(I) && sizeof(G) == 9 * sizeof(I));
__constant__ I main_f[17], aux_f[9];

void check(cudaError_t code) {
  if (code != cudaSuccess) {
    std::fprintf(stderr, "CUDA: %s\n", cudaGetErrorString(code));
    std::exit(1);
  }
}

// x,y < 886000, q <= 886000. Both kernels have 3x+y < 6q, hence at
// most two summands, each <= U*x. Profile products and both numerators
// (even 4*U*886000^2) fit signed 64 bits. No floating point is used.
template <int scale> __device__ I value(const I *f, int x, int z) {
  if (z <= 0)
    return 0;
  if (z >= 2 * x)
    return U * x;
  int k = z * scale / x;
  return f[k] * x + (z * scale - k * x) * (f[k + 1] - f[k]);
}

template <int scale> __device__ I height(const I *f, int x, int y, int q, bool plus) {
  I result = 0;
  for (int d = 2 * q; d <= 3 * x + y; d += 2 * q) {
    int b = d - x - y;
    I h = value<scale>(f, x, b + 2 * y) - (b < 0 && !plus ? -U * b : value<scale>(f, x, b));
    if (h > 0)
      result += h;
  }
  return result;
}

__device__ I up(I u, I d) { return (u + d - 1) / d; }

__global__ void mixed(Sum *output) {
  const int index = blockIdx.y, q = 200 * (index + first), a = blockIdx.x + 1;
  const int cut = 4 * q / (3 * p), x = a * p;
  if (a > cut)
    return;
  // floor(cut/g) is the mixed cutoff. A pair contributes once per g
  // satisfying a <= floor(cut/g) < b. Only the fifth column stops at g=4.
  int stop = min(7, cut / a);
  Sum s[5]{};
  for (int b = max(a + 1, 2 * q / p - 3 * a) + threadIdx.x; b * p < 2 * q; b += threads) {
    if ((a % 2 == 0 && b % 2 == 0) || (a % 3 == 0 && b % 3 == 0) ||
        (a % 5 == 0 && b % 5 == 0))
      continue;
    int skip = cut / b;
    if (stop <= skip)
      continue;
    int y = b * p;
    I w = up(height<8>(main_f, x, y, q, false) * q, I(x) * y);
    for (int j = 0; j < 4; ++j) {
      int floor = 55000 + 5000 * j;
      if (w > floor)
        s[j] += (w - floor) * (stop - skip);
    }
    int copies = min(4, stop) - skip;
    if (copies > 0) {
      I v = up(height<4>(aux_f, x, y, q, false) * q, I(x) * y);
      if (v > 58000)
        s[4] += (v - 58000) * copies;
    }
  }
  // y > 4q/(3g), so each contribution <= ceil(2Uq/y) <= 1050000.
  // Even 7*2800*4200 such terms fit in 47 bits. Integer atomics are exact.
  for (int j = 0; j < 5; ++j) {
    Sum z = s[j];
    for (int d = 16; d; d /= 2)
      z += __shfl_down_sync(0xffffffff, z, d);
    if (threadIdx.x % 32 == 0 && z)
      atomicAdd(output + 6 * index + j, z);
  }
  if (threadIdx.x == 0)
    atomicAdd(output + 6 * index + 5, 1ULL);
}

__device__ unsigned entry(int a, int b, int q) {
  if ((a % 3 == 0 && b % 3 == 0) || (a % 5 == 0 && b % 5 == 0) ||
      (a % 4 == 0 && b % 4 == 0))
    return 0;
  int x = min(a, b) * p, y = max(a, b) * p;
  if (a % 2 == 0 && b % 2 == 0)
    q *= 2;
  if (3 * y + x <= 2 * q)
    return 0;
  I h = height<4>(aux_f, x, y, q, false) + height<4>(aux_f, y, x, q, true);
  I v = up(h * q, 2LL * x * y);
  assert(v >= 0 && v < (1 << 17));
  return unsigned(v);
}

// All threads call this in the same order. At most 2800 summands below
// 2^17, including the sum of excesses over the selected threshold.
__device__ unsigned block_sum(unsigned x) {
  __shared__ unsigned partial[threads / 32];
  for (int d = 16; d; d /= 2)
    x += __shfl_down_sync(0xffffffff, x, d);
  if (threadIdx.x % 32 == 0)
    partial[threadIdx.x / 32] = x;
  __syncthreads();
  unsigned total = 0;
  for (int j = 0; j < threads / 32; ++j)
    total += partial[j];
  __syncthreads();
  return total;
}

__global__ void low(I *rows) {
  const int index = blockIdx.y, q = 200 * (index + first), a = blockIdx.x + 1;
  const int cut = 4 * q / (3 * p);
  if (a > cut)
    return;
  unsigned t[items];
  for (int i = 0; i < items; ++i) {
    int b = 1 + threadIdx.x + i * threads;
    t[i] = b <= cut ? entry(a, b, q) : 0;
  }
  // Select the (j+1)-st largest entry. Padding by zeros is harmless
  // since j < cut. Check both ranks explicitly, including ties.
  const unsigned budget = 18 * q, j = budget / price;
  unsigned pivot = 0;
  for (unsigned bit = 1u << 16; bit; bit >>= 1) {
    unsigned trial = pivot + bit, votes = 0;
    for (unsigned x : t)
      votes += (x >= trial);
    if (block_sum(votes) > j)
      pivot = trial;
  }
  unsigned gt = 0, ge = 0, excess = 0;
  for (int i = 0; i < items; ++i) {
    if (threadIdx.x + i * threads >= unsigned(cut))
      continue;
    gt += (t[i] > pivot);
    ge += (t[i] >= pivot);
    if (t[i] > pivot)
      excess += t[i] - pivot;
  }
  gt = block_sum(gt);
  ge = block_sum(ge);
  excess = block_sum(excess);
  if (threadIdx.x == 0) {
    assert(gt <= j && j < ge);
    rows[index * width + a - 1] = I(pivot) * budget + I(price) * excess;
  }
}

int main() {
  assert(F[0] == 0 && F[16] == U && std::is_sorted(F, F + 17));
  assert(G[0] == 0 && G[8] == U && std::is_sorted(G, G + 9));
  check(cudaMemcpyToSymbol(main_f, F, sizeof(F)));
  check(cudaMemcpyToSymbol(aux_f, G, sizeof(G)));
  std::vector<Sum> sums(count * 6);
  std::vector<I> rows(count * width);
  Sum *d_sums;
  I *d_rows;
  const size_t nb = sums.size() * sizeof(Sum), nr = rows.size() * sizeof(I);
  check(cudaMalloc(&d_sums, nb));
  check(cudaMalloc(&d_rows, nr));
  check(cudaMemset(d_sums, 0, nb));
  check(cudaMemset(d_rows, 0xff, nr));
  dim3 grid(width, count);
  mixed<<<grid, threads>>>(d_sums);
  check(cudaGetLastError());
  low<<<grid, threads>>>(d_rows);
  check(cudaGetLastError());
  check(cudaDeviceSynchronize());
  check(cudaMemcpy(sums.data(), d_sums, nb, cudaMemcpyDeviceToHost));
  check(cudaMemcpy(rows.data(), d_rows, nr, cudaMemcpyDeviceToHost));
  check(cudaFree(d_sums));
  check(cudaFree(d_rows));

  for (int index = 0; index < count; ++index) {
    const int n = index + first, q = 200 * n, cut = 4 * q / (3 * p);
    assert(sums[6 * index + 5] == Sum(cut));
    I *row = rows.data() + index * width;
    const I budget = 18 * q;
    for (int k = 0; k < cut; ++k)
      assert(0 <= row[k] && row[k] < (1LL << 17) * budget);
    std::sort(row, row + cut, std::greater<I>());
    // 2^17 * (18*443000)^2 < 2^63. The host also uses -ftrapv.
    I w = 0, remaining = budget;
    for (int k = 0; k < cut && remaining; ++k) {
      I take = std::min<I>(price, remaining);
      w += take * row[k];
      remaining -= take;
    }
    assert(!remaining);
    std::printf("%d", n);
    for (int j = 0; j < 5; ++j)
      std::printf(" %llu", sums[6 * index + j]);
    std::printf(" %lld\n", w);
  }
}
