/* Store buffering against its relayed variants, on real cores.

   SB        T0: x=1; a=y        T1: y=1; b=x                          weak: a=0 b=0
   relay 1   T0: x=1; a=y        T1: y=1      T2: b=y; z=1   T3: c=z; d=x
                                                                       weak: a=0 b=1 c=1 d=0
   relay 2   as relay 1, with one more hop  T3: c=z; u=1   T4: e=u; d=x
                                                                       weak: a=0 b=1 c=1 e=1 d=0

   All three weak outcomes are allowed by x86-TSO (only write->read order is relaxed).
   In a world of one place with a fixed delay per thread, SB is always available and the
   relayed outcomes need thread 0's write to stay in flight longer than a whole relay.

   build: gcc -O2 -pthread relay_sb.c -o relay_sb
   run:   ./relay_sb MODE ITERATIONS JITTER GAP WARM
          MODE 0/1/2 as above; JITTER: random start offset (spin steps) per thread;
          GAP: spin steps between thread 0's (and in SB thread 1's) write and read;
          WARM: 1 = the last reader touches x before the round starts.                    */
#define _GNU_SOURCE
#include <pthread.h>
#include <sched.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define B (1 << 13)
typedef struct { _Atomic int v; char pad[60]; } cell;
typedef struct { _Atomic long v; char pad[56]; } counter;

static cell *X, *Y, *Z, *U;
static counter go __attribute__((aligned(64)));
static counter done[8] __attribute__((aligned(64)));
static uint8_t *out[8][2];
static int mode, nthreads, jitter, gap, warm;
static long iterations;

static inline void spin(int n) { for (volatile int k = 0; k < n; k++) ; }
static inline void wr(cell *c) { atomic_store_explicit(&c->v, 1, memory_order_relaxed); }
static inline int rd(cell *c) { return atomic_load_explicit(&c->v, memory_order_relaxed); }

static void pin(int cpu) {
    cpu_set_t s; CPU_ZERO(&s); CPU_SET(cpu, &s);
    pthread_setaffinity_np(pthread_self(), sizeof s, &s);
}

static void *worker(void *arg) {
    int t = (int)(intptr_t)arg, last = nthreads - 1;
    uint64_t r = 88172645463325252ull * (t + 1);
    pin(t);
    for (long i = 0; i < iterations; i++) {
        int k = i & (B - 1);
        if (warm && t == last) (void)rd(&X[k]);
        r ^= r << 13; r ^= r >> 7; r ^= r << 17;
        int j = jitter ? (int)(r % (unsigned)(jitter + 1)) : 0;
        while (atomic_load_explicit(&go.v, memory_order_acquire) <= i) ;
        spin(j);
        int a = 0, b = 0;
        if (t == 0) { wr(&X[k]); spin(gap); a = rd(&Y[k]); }
        else if (mode == 0) { wr(&Y[k]); spin(gap); a = rd(&X[k]); }
        else if (t == 1) { wr(&Y[k]); }
        else if (t == last) { a = rd(t == 3 ? &Z[k] : &U[k]); b = rd(&X[k]); }
        else if (t == 2) { a = rd(&Y[k]); wr(&Z[k]); }
        else { a = rd(&Z[k]); wr(&U[k]); }
        out[t][0][k] = (uint8_t)a; out[t][1][k] = (uint8_t)b;
        atomic_store_explicit(&done[t].v, i + 1, memory_order_release);
    }
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: %s MODE ITERATIONS JITTER GAP WARM\n", argv[0]); return 2; }
    mode = atoi(argv[1]); iterations = atol(argv[2]); jitter = atoi(argv[3]); gap = atoi(argv[4]); warm = atoi(argv[5]);
    nthreads = mode == 0 ? 2 : mode == 1 ? 4 : 5;
    iterations &= ~(long)(B - 1);
    cell **cells[4] = {&X, &Y, &Z, &U};
    for (int c = 0; c < 4; c++) { *cells[c] = aligned_alloc(64, sizeof(cell) * B); memset(*cells[c], 0, sizeof(cell) * B); }
    for (int t = 0; t < nthreads; t++) for (int s = 0; s < 2; s++) out[t][s] = calloc(B, 1);
    pthread_t th[8];
    pin(5);
    for (int t = 0; t < nthreads; t++) pthread_create(&th[t], 0, worker, (void *)(intptr_t)t);
    long weak = 0, relay = 0, relay_and_early = 0;
    for (long i = 0; i < iterations; i++) {
        atomic_store_explicit(&go.v, i + 1, memory_order_release);
        for (int t = 0; t < nthreads; t++)
            while (atomic_load_explicit(&done[t].v, memory_order_acquire) <= i) ;
        if ((i & (B - 1)) == B - 1) {
            int last = nthreads - 1;
            for (int k = 0; k < B; k++) {
                int a = out[0][0][k];
                if (mode == 0) { weak += !a && !out[1][0][k]; continue; }
                int chain = out[2][0][k] && out[last][0][k] && (mode == 1 || out[3][0][k]);
                relay += chain;
                relay_and_early += chain && !a;
                weak += chain && !a && !out[last][1][k];
            }
            for (int c = 0; c < 4; c++) memset(*cells[c], 0, sizeof(cell) * B);
        }
    }
    for (int t = 0; t < nthreads; t++) pthread_join(th[t], 0);
    if (mode == 0)
        printf("SB       jitter %4d gap %4d: %ld rounds, weak %ld (%.2e)\n", jitter, gap, iterations, weak, (double)weak / iterations);
    else
        printf("relay %d  jitter %4d warm %d: %ld rounds, relay completed %ld, of those thread 0 read early %ld, weak %ld\n",
               mode, jitter, warm, iterations, relay, relay_and_early, weak);
    return 0;
}
