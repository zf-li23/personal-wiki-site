---
title: Parallel Processors
description: "Why parallelism is hard in the multicore era: Amdahl's law, Gustafson's law, strong and weak scaling, load balancing; Flynn's taxonomy, multimedia SIMD extensions, vector architectures and the RISC-V V extension; fine-grained, coarse-grained, and simultaneous multithreading; shared-memory multiprocessors, UMA and NUMA, parallel reduction, memory consistency models (sequential consistency, TSO, RVWMO), LR/SC and AMO; the SIMT model of GPUs, SM structure, occupancy, branch divergence, and Tensor Cores; message-passing clusters and warehouse-scale computers; interconnection network topologies and bisection bandwidth; parallel benchmarks and the roofline model; domain-specific architectures, systolic arrays, and the TPU."
source_hash: 376f1abf72ca
---

The processors discussed in the previous chapters execute one instruction stream at a time: the **instruction pipeline** of [4.10.8](/4.10.8) and the **superscalar** and **out-of-order execution** techniques of [4.10.9](/4.10.9) mine parallelism inside that single stream, and the programmer does not have to rewrite the program. Around 2005 the **power wall** ([4.10.1](/4.10.1)) made it hard to keep raising the clock frequency and issue width of a single core, and the transistors supplied by **Moore's law** were put into multiple cores on one chip instead. Since then, making a program faster has required writing it as a parallel program. This last chapter of the course discusses, from the hardware point of view, several kinds of parallel processors: vector and SIMD machines, hardware multithreading, shared-memory multicores, GPUs, message-passing clusters and warehouse-scale computers, and accelerators tailored to domains such as deep learning. Two questions run through the whole chapter: how the parallel units share data and synchronize, and whether the **bandwidth** of the **memory hierarchy** can keep them fed. The hardware basis of shared memory is the **cache coherence** of [4.10.13](/4.10.13); software mechanisms such as threads, locks, and condition variables are in [4.11.6](/4.11.6), jobs and MPI on clusters are in [4.11.11](/4.11.11), and collective communication and parallelism strategies for training large models are in [4.7.8](/4.7.8).

## 20.1. Motivation and Difficulties of Parallelism

### 20.1.1. Multiprocessors and Levels of Parallelism

**Definition 20.1.1 (Multiprocessor and Multicore Processor)** A computer system with two or more processors that cooperate on tasks is called a **multiprocessor**. A processor that integrates several processors (called cores) on a single chip is called a **multicore processor**.

A multiprocessor has two possible goals. One is throughput: running many independent tasks at the same time (requests on a web server, batch jobs). The other is shortening the response time of a single task, which requires rewriting a program as a parallel processing program so that several processors work on different parts of it simultaneously. The former is easy; the latter is the difficulty of this chapter.

**Definition 20.1.2 (Levels of Parallelism)** By the unit of work that can proceed simultaneously, parallelism has several levels. Overlapped or simultaneous execution of independent instructions in one instruction stream is **instruction-level parallelism** (ILP); applying the same operation to many data elements is **data-level parallelism** (DLP); simultaneous execution of multiple instruction streams (threads or processes) is **thread-level parallelism** (TLP); and simultaneous handling of a large number of independent user requests is **request-level parallelism**.

ILP is exploited automatically in hardware by pipelining, superscalar issue, and out-of-order execution; DLP is exploited by SIMD, vector processors, and GPUs (§20.2, §20.5); TLP is exploited by hardware multithreading and multiprocessors (§20.3, §20.4); and request-level parallelism is the main mode of work of warehouse-scale computers (§20.6).

### 20.1.2. Why Parallel Programs Are Hard to Write

Speeding up a task by nearly a factor of $p$ with $p$ processors requires solving several problems: dividing the work into parts of similar size (partitioning and load balancing), arranging the execution of the parts (scheduling), exchanging intermediate results between parts (communication), and waiting for other parts to finish (synchronization). The more processors there are, the smaller each share of work is, and the larger the relative cost of communication and synchronization. A more fundamental limit is **Amdahl's law** ([4.10.1](/4.10.1)): if the parallelizable part accounts for a fraction $f$ of the execution time on one processor, the **speedup** with $p$ processors is

$$
S(p) = \frac{1}{(1 - f) + f/p} < \frac{1}{1 - f}.
\tag{20.1}
$$

**Example 20.1.1** To obtain a speedup of 90 with 100 processors, what is the largest fraction that the serial part may occupy?

By Eq. (20.1), $90 = 1/\bigl((1 - f) + f/100\bigr)$, that is, $1 - 0.99f = 1/90$, which gives $f = (1 - 1/90)/0.99 \approx 0.99888$. The serial part can take only about $0.11\%$ of the original execution time: even initialization, input and output, and the final summary must be almost entirely parallelized.

:::

**Definition 20.1.3 (Parallel Efficiency)** The ratio of the speedup on $p$ processors to the number of processors, $E(p) = S(p)/p$, is called the **parallel efficiency**.

### 20.1.3. Strong Scaling, Weak Scaling, and Gustafson's Law

Amdahl's law assumes a fixed problem size. In practice, when a machine gets bigger people tend to solve bigger problems, and as the problem grows its parallelizable part usually grows faster than its serial part.

**Definition 20.1.4 (Strong and Weak Scaling)** The speedup measured when the problem size is held fixed while the number of processors increases is called **strong scaling**; the speedup measured when the problem size grows in proportion to the number of processors (the work per processor stays constant) is called **weak scaling**.

**Example 20.1.2** Consider computing the sum of 10 scalars and the sum of two $10 \times 10$ matrices; only the matrix addition can be parallelized, and one addition takes time $t$. Find the speedup with 10 and with 40 processors, and then enlarge the matrices to $20 \times 20$.

One processor needs $10t + 100t = 110t$. With 10 processors: $100t/10 + 10t = 20t$, a speedup of $5.5$ and an efficiency of $55\%$. With 40 processors: $100t/40 + 10t = 12.5t$, a speedup of $8.8$ and an efficiency of $22\%$.

For $20 \times 20$ matrices one processor needs $410t$. With 10 processors: $400t/10 + 10t = 50t$, a speedup of $8.2$ ($82\%$); with 40 processors: $400t/40 + 10t = 20t$, a speedup of $20.5$ ($51\%$). Once the problem is larger, the same number of processors achieves a much higher efficiency.

:::

Taking the execution time on the parallel machine as the baseline, let the serial part occupy a fraction $s$ of it. The same work then takes $s + (1 - s)p$ on a single processor, which gives:

**Theorem 20.1.1 (Gustafson's Law)** If the serial part occupies a fraction $s$ of the execution time on $p$ processors, and the problem size is scaled up so that the parallel part exactly fills the $p$ processors, then the scaled speedup relative to a single processor is

$$
S_{\mathrm{scaled}}(p) = s + (1 - s)\,p = p - s\,(p - 1).
\tag{20.2}
$$

For example, with $s = 0.05$ and $p = 64$, $S_{\mathrm{scaled}} = 60.85$. The two laws do not contradict each other: the $f$ of Amdahl's law is a fraction of the fixed problem on one processor, whereas the $s$ of Gustafson's law is a fraction of the enlarged problem on the parallel machine. The memory hierarchy can overturn the common belief that weak scaling is easier: if the enlarged data no longer fit in the last-level cache, performance can be even worse than under strong scaling.

![Amdahl's law and Gustafson's law: on the left the problem size is fixed and the speedup is capped by 1/(1−f); on the right the problem size grows with the number of processors and the speedup approaches linear](./plots/scaling-laws.py)

### 20.1.4. Load Balancing

**Example 20.1.3** On the $20 \times 20$ problem of Example 20.1.2 with 40 processors, suppose one processor takes $5\%$ (instead of $2.5\%$) of the parallel work. What is the speedup? What if it takes $12.5\%$?

$5\%$ is 20 additions, and the other 39 processors share the remaining 380. The execution time is set by the slowest processor: $\max(380t/39,\ 20t) + 10t = 30t$, so the speedup is $410/30 \approx 13.7$, and the other processors work for only about $9.7t$ out of $20t$. $12.5\%$ is 50 additions: $\max(350t/39,\ 50t) + 10t = 60t$, and the speedup drops to about $6.8$. When a single processor carries twice the average load, the speedup loses one third.

## 20.2. Flynn's Taxonomy, SIMD, and Vector Processors

### 20.2.1. Flynn's Taxonomy

**Definition 20.2.1 (Flynn's Taxonomy)** According to the number of instruction streams and data streams, Flynn (1966) divided computers into four classes, called **Flynn's taxonomy**: **SISD** (single instruction stream, single data stream; the traditional uniprocessor), **SIMD** (single instruction stream, multiple data streams; one instruction acts on several data items at once), **MISD** (multiple instruction streams, single data stream; there is no commercial example in the strict sense), and **MIMD** (multiple instruction streams, multiple data streams; multiprocessors).

A program on a MIMD machine is usually not written separately for each processor. Instead one program is written and executed by all processors, each using its processor number to decide which part of the data to handle and which branch to take; this programming style is called *SPMD* (single program, multiple data). MPI programs and GPU kernels are both SPMD.

The advantages of SIMD are that all execution units are driven synchronously by a single program counter, so the cost of the control unit is amortized over many datapaths; only one copy of the code is needed, so instruction fetch bandwidth is small; and to the programmer it looks almost the same as SISD. Its weakness is conditional branches: when units with different data must take different paths, the units that should not execute can only be masked off, and the efficiency of an $n$-way branch drops to $1/n$. SIMD is therefore best suited to regular array loops.

### 20.2.2. Multimedia SIMD Extensions

Starting with MMX in 1996 (8/16/32-bit integer subword parallelism on 64-bit registers), x86 went through SSE (128 bits) and AVX/AVX2 (256 bits) to AVX-512 (512 bits, 32 registers plus 8 mask registers), and in recent years Intel has used AVX10 to unify the subsets supported across its product lines; Arm has the 128-bit Neon. Such extensions encode the width and data type of an operation in the opcode, so every widening adds a large batch of new instructions (there are now over a thousand); programs must be compiled separately for each width, and loop tails whose length is not a multiple of the width are hard to handle.

### 20.2.3. Vector Architectures

**Definition 20.2.2 (Vector Processor)** A processor that loads data elements from memory in groups into a set of very long **vector registers**, operates on the elements in the registers one after another with pipelined functional units, and writes the results back to memory in groups is called a **vector processor**.

Vector architectures originated with the Cray-1 in the 1970s, and they are more elegant than fixed-width SIMD extensions:

- vector length register: the number of elements processed by one instruction is given by a register rather than written in the opcode, so the same binary can run on machines with different hardware vector lengths;
- multiple lanes: the functional units are replicated into several lanes, element $i$ is processed by lane $i \bmod L$, and $L$ lanes complete $L$ elements per cycle;
- chaining: a later vector instruction need not wait for the previous one to finish completely but starts using results as soon as the first one is produced, which is a kind of forwarding between vector instructions;
- strided access and gather/scatter: memory is accessed with a fixed stride or through an index vector, which handles matrix columns and sparse data;
- masking: a mask register restricts an operation to the elements that satisfy a condition, turning the `if` in a loop into branch-free code.

One vector instruction replaces the instruction fetch, decode, and branch of an entire loop, which removes the control hazards in the loop; the elements are independent of each other, so the pipeline does not need to check for data hazards between elements. Arm's SVE/SVE2 (vector length between 128 and 2048 bits, chosen by the implementation; 512 bits in Fujitsu's A64FX) and the RISC-V V extension both adopt this "vector-length agnostic" design.

### 20.2.4. The RISC-V V Extension

The RISC-V V extension (RVV 1.0, ratified in 2021) has 32 vector registers `v0`–`v31`, each VLEN bits wide (chosen by the implementation, a power of 2). A program uses `vsetvli` to request the number of elements to process, and the hardware returns in `vl` the number actually processed this time:

- SEW (selected element width): the element width, `e8`, `e16`, `e32`, `e64`;
- LMUL: the register group multiplier; `m8` means that 8 registers are joined into a group and used as one register; the number of elements a group can hold is $\mathrm{VLMAX} = \mathrm{VLEN} \times \mathrm{LMUL}/\mathrm{SEW}$;
- `vl` $= \min(\text{remaining elements}, \mathrm{VLMAX})$; `ta` and `ma` mean that the values of tail elements and masked-off elements do not matter; `v0` doubles as the mask register.

**Example 20.2.1** Write the scalar loop and the RVV loop for DAXPY ($\boldsymbol{y} \leftarrow a\boldsymbol{x} + \boldsymbol{y}$, double precision), and compare the number of instructions executed for $n = 64$ and VLEN $= 512$ bits.

The scalar loop executes 8 instructions per element, $8 \times 64 = 512$ in total:

```asm
# a0 = n, fa0 = a, a1 = &x[0], a2 = &y[0]
loop:
    fld     ft0, 0(a1)            # x[i]
    fld     ft1, 0(a2)            # y[i]
    fmadd.d ft1, fa0, ft0, ft1    # a * x[i] + y[i]
    fsd     ft1, 0(a2)
    addi    a1, a1, 8
    addi    a2, a2, 8
    addi    a0, a0, -1
    bnez    a0, loop
```

The vector loop processes `vl` elements per iteration; cutting a loop into segments according to the capability of the hardware in this way is called *strip mining*:

```asm
daxpy:
    vsetvli t0, a0, e64, m8, ta, ma   # t0 = vl = min(n, VLMAX)
    vle64.v v0, (a1)                  # load vl elements of x
    vle64.v v8, (a2)                  # load vl elements of y
    vfmacc.vf v8, fa0, v0             # v8[i] += a * v0[i]
    vse64.v v8, (a2)                  # store y
    sub     a0, a0, t0                # elements left
    slli    t1, t0, 3                 # bytes done = vl * 8
    add     a1, a1, t1
    add     a2, a2, t1
    bnez    a0, daxpy
    ret
```

With VLEN $= 512$, LMUL $= 8$, and SEW $= 64$, $\mathrm{VLMAX} = 512 \times 8/64 = 64$, so the loop body executes once, for 10 instructions (11 with `ret`), about $1/50$ of the scalar version. The same code on a machine with VLEN $= 128$ has $\mathrm{VLMAX} = 16$ and loops 4 times, without recompilation; when $n$ is not a multiple of VLMAX, the last `vl` automatically becomes smaller, and there is no separate tail loop.

## 20.3. Hardware Multithreading

The instruction stream of a single thread often stalls on cache misses, long-latency operations, or dependences, and most of the issue slots of a superscalar core are empty most of the time. Hardware multithreading fills this idle time with instructions from other threads.

**Definition 20.3.1 (Hardware Multithreading)** A technique that keeps the state of several threads inside one processor core (a copy of the register file and a PC for each), lets these threads share the functional units of the core, and allows quick switching among them (without an operating-system context switch) is called **hardware multithreading**.

Each such thread context is what RISC-V calls a **hart** ([4.10.10](/4.10.10)); a thread switch only exchanges a **register file** and a PC, which is several orders of magnitude faster than an operating-system **context switch**.

**Definition 20.3.2 (Fine-Grained, Coarse-Grained, and Simultaneous Multithreading)** Multithreading that switches to another ready thread every clock cycle and issues in a round-robin fashion is called **fine-grained multithreading**; multithreading that switches only when the current thread meets an expensive stall (such as a last-level cache miss) is called **coarse-grained multithreading**; and multithreading in a multiple-issue, dynamically scheduled processor that issues instructions from several threads within the same clock cycle is called **simultaneous multithreading** (SMT).

| Approach | Stalls hidden | Cost |
|---|---|---|
| Fine-grained | Both short and long stalls | Each thread runs slower (when other threads are ready, it can issue only once every few cycles) |
| Coarse-grained | Only long stalls | The pipeline must be drained on a switch, with a start-up cost of several cycles; short stalls cannot be exploited |
| SMT | Fills both the stalled cycles and the issue slots left unused in the same cycle | Threads must be distinguished in renaming, issue queues, and the **reorder buffer**; threads compete for caches and functional units |

![Issue slots of a 4-issue core over 12 cycles: a single-threaded superscalar leaves many slots empty; coarse-grained multithreading switches at long stalls; fine-grained multithreading changes thread every cycle; simultaneous multithreading mixes instructions of several threads in the same cycle (at most two threads per cycle in the figure)](./plots/multithreading.py)

SMT is feasible because an out-of-order core already has **register renaming** and issue-when-ready machinery, so it only has to give each thread its own architectural state and its own commit. Intel calls its SMT Hyper-Threading, and AMD's Zen series and IBM POWER (8 threads per core) all support SMT. SMT improves throughput, with a typical gain of 10%–30%; the price is that single-thread performance may drop, and threads on the same core can form side channels through the shared caches and predictors. A recent trend is to replace SMT with more small cores: some Intel client processors since 2024 have dropped Hyper-Threading in favor of many energy-efficient E cores, and Apple's M series has never used SMT. GPUs take fine-grained multithreading to the extreme (§20.5).

## 20.4. Shared-Memory Multiprocessors

### 20.4.1. UMA and NUMA

**Definition 20.4.1 (Shared-Memory Multiprocessor)** A multiprocessor in which all processors share a single physical address space and access shared data with ordinary loads and stores is called a **shared memory multiprocessor** (SMP). An SMP in which the latency of accessing any memory location is roughly the same is called a **uniform memory access** (UMA) multiprocessor; one in which accessing local memory is faster than accessing memory attached to another processor is called a **nonuniform memory access** (NUMA) multiprocessor.

Single-chip multicores used to be approximately UMA; today's large server processors are almost all NUMA. For example, the AMD EPYC 9005 packages 8–16 compute chiplets (8 cores each for Zen 5, up to 128 cores; 16 cores each for Zen 5c, up to 192 cores) around one I/O chiplet, with all 12 DDR5 channels attached to the I/O chiplet, so different cores see different latencies to different channels; the two processors of a dual-socket server are further connected by Infinity Fabric (AMD) or UPI (Intel), and a cross-socket access takes about 1.5–2 times as long as a local one. The operating system therefore provides NUMA-aware scheduling and memory allocation (Linux `numactl` and the first-touch allocation policy), and programmers should let threads mainly access local memory. **CXL** memory expansion ([4.10.16](/4.10.16)) is a still more distant kind of NUMA node.

Shared memory makes data sharing simple, but it needs two kinds of hardware support. One is a **cache coherence** protocol (**snooping protocol** or **directory-based coherence**, the **MESI protocol**; see [4.10.13](/4.10.13)), which makes the caches of all cores give consistent values for the same location. The other is the primitives for synchronization and the specification of the order of memory accesses (§20.4.3, §20.4.4).

### 20.4.2. Example: Parallel Summation and Reduction

**Definition 20.4.2 (Reduction)** The operation that combines a set of values into one value with an associative binary operation (addition, maximum, and so on) is called a **reduction**.

**Example 20.4.1** Compute the sum of the array `a[0..n-1]` on a shared-memory multiprocessor with $p$ cores ($p$ a power of 2).

First each core computes a partial sum over its own segment, and then the partial sums are combined by a tree reduction: in each round, the core with number less than `half` adds the partial sum of core `id + half` to its own, and the rounds are separated by a barrier (Definition 20.4.3); after $\log_2 p$ rounds `partial[0]` is the total:

```c
// executed by every thread; id = 0 .. p-1, chunk = n / p
partial[id].v = 0.0;
for (long i = id * chunk; i < (id + 1) * chunk; i++)
    partial[id].v += a[i];
for (int half = p / 2; half >= 1; half /= 2) {
    barrier();                       // wait until all partial sums of this round are written
    if (id < half)
        partial[id].v += partial[id + half].v;
}
```

Each element of `partial` should be padded and aligned to a **cache block** (`partial[id].v`); otherwise adjacent cores writing adjacent elements cause **false sharing**. The barrier cannot be omitted: without it a consumer may read an old value before the producer has written, which is a **data race**. In real programming OpenMP does all of this in one line:

```c
#pragma omp parallel for reduction(+:s)
for (long i = 0; i < n; i++)
    s += a[i];
```

OpenMP creates a private `s` for every thread and performs the reduction automatically when the loop ends. With $p = 64$ the reduction needs only 6 rounds, and the cost lies mainly in the barriers.

:::

**Definition 20.4.3 (Barrier Synchronization)** Synchronization in which every thread of a group waits after reaching a certain point in the program until all threads have reached that point and then all continue together is called **barrier synchronization**, or a barrier for short.

A barrier is usually implemented with an atomic counter: each arriving thread atomically increments the counter, the last arrival resets it to zero and flips a shared "phase" flag, and the other threads spin until the flag changes (flipping the phase lets the same barrier be used repeatedly).

### 20.4.3. Memory Consistency Models

**Cache coherence** specifies only the reads and writes of a single location; in what order reads and writes to different locations appear to other cores is specified by a memory consistency model.

**Definition 20.4.4 (Memory Consistency Model)** The specification, made by an instruction set architecture, of which results can be observed for loads and stores executed concurrently by several processors (harts) is called the **memory consistency model**, also called the memory model.

**Definition 20.4.5 (Sequential Consistency)** A multiprocessor satisfies **sequential consistency** (SC; Lamport, 1979) if the result of any execution is the same as that of an execution in which the memory accesses of all processors are performed one at a time in a single global order, and the accesses of each processor keep their program order in that order.

Sequential consistency is the most intuitive model, but it forbids almost all optimizations that reorder memory accesses. The most obvious is the **write buffer**: once a store is placed in the write buffer the processor carries on, and a later load to another address may be seen by other cores before this store. The table below shows two litmus tests (initially `x = y = 0`; `r1` and `r2` are registers):

| Litmus test | Core 0 | Core 1 | Outcome of interest | SC | TSO (x86) | RVWMO |
|---|---|---|---|---|---|---|
| Store buffering (SB) | `x = 1; r1 = y` | `y = 1; r2 = x` | `r1 = r2 = 0` | forbidden | allowed | allowed |
| Message passing (MP) | `x = 1; y = 1` | `r1 = y; r2 = x` | `r1 = 1, r2 = 0` | forbidden | forbidden | allowed |

**Definition 20.4.6 (Total Store Order)** The memory consistency model that allows only a processor's store to be bypassed by a later load to a different address (that is, allows a write buffer), keeps all other program order, and in which all processors see the stores in the same order, is called **total store order** (TSO).

x86 and SPARC use TSO. The base model of RISC-V is *RVWMO* (RISC-V weak memory ordering): except for the orders required by accesses to the same address, address/data/control dependences, `fence`, and atomic instructions with acquire/release semantics, loads and stores may be reordered; this makes it easier for out-of-order cores, nonblocking caches, and complex interconnects to reach high performance. Like TSO, RVWMO is multi-copy atomic: once a store is seen by some hart other than the writer, it is visible to all harts. The optional Ztso extension provides TSO, which eases porting software from x86 and binary translation.

Programmers (more often the authors of **compilers** and libraries) use `fence pred, succ` to restore the needed order, where `pred` and `succ` are combinations of `r` and `w` (and `i` and `o` for I/O) and state which kind of earlier access must be observed before which kind of later access:

```asm
# core 0: producer                 a0 = &data, a1 = &flag
    sw    t1, 0(a0)                # data = t1
    fence w, w                     # data becomes visible before flag
    li    t2, 1
    sw    t2, 0(a1)                # flag = 1

# core 1: consumer
wait:
    lw    t0, 0(a1)                # read flag
    beqz  t0, wait
    fence r, r                     # read flag before reading data
    lw    t3, 0(a0)                # guaranteed to see the new data
```

The producer's `fence w, w` guarantees that `data` becomes visible before `flag`, and the consumer's `fence r, r` guarantees that the read of `flag` precedes the read of `data`; so when the consumer sees `flag = 1` it must read the new `data`. Inserting `fence rw, rw` between the store and the load on each of the two cores of the SB program forbids `r1 = r2 = 0`. C/C++ `memory_order_release` and `memory_order_acquire` ([4.11.6](/4.11.6)) compile on RISC-V to such fences or to atomic instructions with the `.rl` and `.aq` bits. Errors in incorrectly synchronized programs under a weak memory model often show up only occasionally on particular hardware and workloads, so one should use ready-made synchronization mechanisms such as locks and atomic variables whenever possible.

### 20.4.4. Atomic Operations: LR/SC and AMO

Locks, barriers, and lock-free data structures are all built on indivisible read-modify-write operations (**atomic operations**, [4.11.6](/4.11.6)). The A extension of RISC-V has two parts.

**Definition 20.4.7 (Load-Reserved and Store-Conditional)** `lr.w rd, (rs1)` (load-reserved) reads the value of a memory location and registers a reservation on that address; `sc.w rd, rs2, (rs1)` (store-conditional) writes only if the reservation is still valid (no other hart has written the reservation set containing this address in the meantime); on success `rd` receives 0, and on failure it receives a nonzero value and nothing is written. This pair of instructions is called **load-reserved/store-conditional** (LR/SC).

LR/SC can be used to construct any read-modify-write, for example **compare-and-swap**:

```asm
# a0 = address, a1 = expected value, a2 = new value; returns a0 = 0 on success
cas:
    lr.w  t0, (a0)          # load and reserve
    bne   t0, a1, fail      # not the expected value
    sc.w  t0, a2, (a0)      # try to store
    bnez  t0, cas           # reservation lost: retry
    li    a0, 0
    ret
fail:
    li    a0, 1
    ret
```

LR/SC is implemented in hardware with the help of the coherence protocol: `lr.w` obtains the cache block exclusively and remembers it, and if the block is invalidated by another core's write before the `sc.w`, the reservation is lost. Compared with x86 `lock cmpxchg`, LR/SC is not affected by the ABA problem (it fails whenever there has been a write in between, even if the value was changed back). To guarantee forward progress, the specification states that a "constrained LR/SC loop" of at most 16 base integer instructions with no other memory accesses inside is guaranteed to eventually succeed.

**Definition 20.4.8 (Atomic Memory Operation)** An atomic instruction that, within a single instruction, reads a memory location, computes, writes back, and returns the old value to a register is called an **atomic memory operation** (AMO). RISC-V provides `amoswap`, `amoadd`, `amoand`, `amoor`, `amoxor`, `amomax[u]`, and `amomin[u]` (in `.w` and `.d` forms); the Zacas extension adds the compare-and-swap `amocas`.

An AMO can be executed in the cache, or handed to a shared cache or memory controller to be executed "near" the data, which avoids moving a heavily contended block back and forth between cores; counters and reductions therefore often use `amoadd`. Atomic instructions all have two bits, `aq` and `rl`: `aq` keeps later memory accesses from moving before it, and `rl` keeps earlier memory accesses from moving after it, which corresponds exactly to acquiring and releasing a lock. A **spin lock** can be written as:

```asm
# a0 = address of the lock word (0 = free)
    li    t0, 1
acquire:
    lw    t1, 0(a0)                # test: spin on a local cached copy
    bnez  t1, acquire
    amoswap.w.aq t1, t0, (a0)      # test-and-set with acquire semantics
    bnez  t1, acquire              # someone else got it first
    # ... critical section ...
    amoswap.w.rl x0, x0, (a0)      # release: store 0 after the critical section
```

Spinning first with an ordinary load (test-and-test-and-set) means that while the lock is held the accesses hit only in the local cache and generate no coherence traffic ([4.10.13](/4.10.13)).

## 20.5. Graphics Processing Units

### 20.5.1. From the Graphics Pipeline to General-Purpose Computing

The **graphics processing unit** (GPU) was originally designed for three-dimensional graphics: each frame requires transforming millions of vertices and shading millions of pixels independently, which is naturally data-level parallel. In 2006 NVIDIA introduced unified programmable shaders and the CUDA programming model, and the GPU became a general-purpose parallel processor; after 2012 the matrix computations of deep learning made the GPU the most important compute component of the data center. Compared with a CPU, the design orientation of a GPU is:

- to spend chip area on a huge number of arithmetic units rather than on large caches, branch prediction, and out-of-order execution;
- to hide the long latency of **main memory** (**high bandwidth memory**, HBM) by hardware switching among thousands of resident threads, rather than reducing latency with caches;
- to obtain 5–10 times the memory bandwidth of a CPU with HBM, at the cost of limited capacity.

The GPU is a coprocessor of the CPU: the CPU runs the operating system and the serial parts, and hands the data-parallel parts to the GPU in the form of kernels.

### 20.5.2. The SIMT Programming Model

In CUDA (and in AMD's HIP and the cross-platform OpenCL and SYCL), the programmer writes scalar code for a single thread, the **GPU kernel**, and specifies the number of threads to launch; threads are organized hierarchically:

- grid: all the threads of one kernel launch;
- thread block: a group of threads into which the grid is divided and which executes on the same SM (at most 1024 threads); threads in a block can communicate through shared memory and synchronize with the barrier `__syncthreads()`; since Hopper, several thread blocks can also form a thread block cluster and access each other's shared memory;
- **warp**: the hardware groups every 32 consecutive threads of a block into one unit, and the threads of a warp fetch and execute instructions together.

**Definition 20.5.1 (SIMT)** The execution model in which the programmer writes independent scalar threads, and the hardware executes the same instruction of a group of threads (a warp) simultaneously on several lanes in SIMD fashion, automatically setting an active mask for the threads that branch, is called **single instruction, multiple threads** (**SIMT**).

```cpp
__global__ void daxpy(int n, double a, const double *x, double *y) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;   // global thread index
    if (i < n)
        y[i] = a * x[i] + y[i];
}

// host code: one thread per element, 256 threads per block
daxpy<<<(n + 255) / 256, 256>>>(n, a, d_x, d_y);
```

Compared with a vector processor: a warp corresponds to a vector instruction of length 32, a CUDA thread corresponds to one element (one lane) of the vector, a thread block corresponds to the body of a strip-mined vectorized loop, and `if (i < n)` corresponds to the mask. The difference is that SIMT leaves vectorization to the hardware and the programmer writes scalar code; each thread computes its own address, so any access pattern can be written, but only when adjacent threads access adjacent addresses can the hardware perform **memory coalescing**, merging the 32 accesses of a warp into a few memory transactions. For using GPUs from Python, see [4.4.7](/4.4.7).

### 20.5.3. The Streaming Multiprocessor

**Definition 20.5.2 (Streaming Multiprocessor)** The processor core of a GPU, consisting of warp schedulers, a large register file, several SIMD lanes (CUDA cores), Tensor Cores, load/store units, and shared memory/L1, and able to keep dozens of warps resident and execute them in turn, is called a **streaming multiprocessor** (SM).

Take the NVIDIA H100 SXM (Hopper architecture, 2022) as an example:

| Level | Specification |
|---|---|
| Whole GPU | 132 SMs, 50 MB L2, 80 GB HBM3 (3.35 TB/s), NVLink 900 GB/s, PCIe 5.0 |
| Each SM | 4 partitions, each with 1 warp scheduler, 32 FP32 lanes, 16 FP64 lanes, and 1 Tensor Core; 128 FP32 lanes in total |
| Memory per SM | 64 K 32-bit registers (256 KB), 256 KB of L1/shared memory (shared memory up to 228 KB) |
| Residency limit per SM | 2048 threads (64 warps), 32 thread blocks |

Every cycle the warp scheduler picks one of the resident, ready warps to issue, which is exactly fine-grained multithreading (Definition 20.3.2): while one warp waits several hundred cycles for memory, other warps continue to execute. The register file is statically partitioned among threads, so switching warps costs nothing. A GPU therefore needs enough resident warps.

**Definition 20.5.3 (Occupancy)** The ratio of the number of warps actually resident on an SM to the maximum number of warps it can hold is called the **occupancy**.

**Example 20.5.1** On an H100, a kernel uses 80 registers per thread, 256 threads per thread block, and 48 KiB of shared memory per block. Find the number of thread blocks that can reside on each SM and the occupancy.

Registers: each block needs $80 \times 256 = 20480$, and $65536/20480 = 3.2$, so at most 3 blocks. Shared memory: $228/48 = 4.75$, so at most 4 blocks. Threads: $2048/256 = 8$ blocks. The thread block limit is 32. Taking the minimum, each SM holds 3 blocks, that is $3 \times 8 = 24$ warps, and the occupancy is $24/64 = 37.5\%$. Reducing the registers per thread to 64 allows 4 blocks by registers and raises the occupancy to $50\%$. Higher occupancy is not always better: using more registers per thread and doing more work per thread (instruction-level parallelism) can also hide latency.

:::

**Example 20.5.2** Estimate the time for the DAXPY above to process $n = 2^{20}$ double-precision elements on an H100.

$2^{20}/256 = 4096$ thread blocks and 32768 warps are launched, while the whole GPU can hold at most $132 \times 64 = 8448$ warps at once, so execution takes about 4 waves. Each element reads $x_i$ and $y_i$ and writes $y_i$, 24 B in total, for only 2 **floating-point operations** (flops); the **arithmetic intensity** is $1/12$ flop/B, far below the compute capability of the GPU, and the time is determined by the HBM bandwidth: $24 \times 2^{20}\,\mathrm{B} / (3.35 \times 10^{12}\,\mathrm{B/s}) \approx 7.5\,\mu\mathrm{s}$, equivalent to about $0.28$ TFLOP/s, less than $1\%$ of the FP64 peak. If the data are still in host memory, transferring $24\,\mathrm{MiB}$ over PCIe 5.0 x16 (about 64 GB/s) takes about 0.4 ms, 50 times slower than the computation: data should stay on the GPU as much as possible.

### 20.5.4. Branch Divergence

**Definition 20.5.4 (Branch Divergence)** When the threads of one warp take different paths at a conditional branch, the hardware can only execute the paths one after another, masking off the threads not on the current path each time, and then restores all threads at the reconvergence point to execute together; this phenomenon is called **branch divergence**.

For example, `if (threadIdx.x % 2) A(); else B();` makes every warp execute `A` with half of its lanes and then `B` with the other half, so the efficiency halves; branching on `threadIdx.x / 32` instead sends the threads of one warp down the same path, and there is no divergence. Since Volta (2017) every thread has its own PC and call stack (independent thread scheduling), so diverged threads can advance in an interleaved fashion and a lock between threads of a warp no longer deadlocks, but execution is still SIMD and the cost of divergence remains.

### 20.5.5. The Memory Hierarchy

| Memory | Location and scope | Order of magnitude on H100 |
|---|---|---|
| Registers | Private to each thread | 256 KB per SM |
| Shared memory | On-chip SRAM, shared within a thread block, explicitly managed by the programmer | Up to 228 KB per SM (shares 256 KB with L1) |
| L1 | One per SM, hardware managed | Same as above |
| L2 | Shared by the whole chip; accesses of all SMs are kept consistent here | 50 MB |
| Global memory | Off-chip HBM, visible to all threads | 80 GB, 3.35 TB/s |

The L1 caches of the SMs are not kept coherent in hardware, and a write becomes visible to other SMs only at L2; synchronization across thread blocks needs atomic operations or fences. Shared memory is a programmer-managed cache: in matrix multiplication, sub-blocks of $A$ and $B$ are read into shared memory and reused repeatedly within the block, which is the **loop tiling** of [4.10.13](/4.10.13); FlashAttention ([4.7.8](/4.7.8)) is an example of applying the same idea to attention. Hopper's TMA (Tensor Memory Accelerator) lets a single thread initiate the asynchronous transfer of a whole tensor tile between global memory and shared memory.

### 20.5.6. Tensor Cores

The computation of deep learning is mainly matrix multiplication. A unit designed specifically for it is:

**Definition 20.5.5 (Tensor Core)** A dedicated arithmetic unit in the SM of a GPU, driven cooperatively by one warp, that performs the multiply-accumulate $D = AB + C$ of a small matrix tile with each instruction (inputs in low precision, accumulation usually in FP32), is called a **Tensor Core**.

The 4 Tensor Cores of each H100 SM together complete 2048 dense FP16/BF16 multiply-accumulates per cycle, 16 times its 128 FP32 lanes; the dense **BF16** peak of the whole GPU is about 989 TFLOP/s, FP8 about 1979 TFLOP/s, while the peak of the FP32 lanes is only 67 TFLOP/s. The generations of Tensor Cores evolve mainly by lowering precision: Volta (2017) FP16, Ampere (2020) added BF16, TF32, and structured sparsity, Hopper (2022) added FP8, and Blackwell (2024) added FP4 (NVFP4, MXFP4). The Blackwell B200 packages two reticle-limit dies as one GPU with a die-to-die interconnect of about 10 TB/s, with 192 GB of HBM3e (about 8 TB/s); the GB200 NVL72 rack connects 72 GPUs through NVLink switches into one NVLink domain with a shared address space. Low-precision formats and mixed-precision training are in [4.7.8](/4.7.8).

### 20.5.7. Comparing GPUs and Multicore CPUs

| Feature | Server CPU (AMD EPYC 9965, 2024) | Data-center GPU (NVIDIA H100 SXM, 2022) |
|---|---|---|
| Cores / SMs | 192 cores | 132 SMs |
| SIMD width per core | AVX-512: 8 double-precision or 16 single-precision | 32 threads per warp; 128 FP32 lanes per SM |
| Hardware threads | 2 per core (SMT), 384 in total | Up to 64 warps per SM, about 270 thousand threads in total |
| Largest cache | 384 MB L3 | 50 MB L2 |
| Memory | 12-channel DDR5, up to several TB, about 0.6 TB/s | 80 GB HBM3, 3.35 TB/s |
| Hardware cache coherence | Among all cores | Only at L2; with the CPU it depends on the interconnect (NVLink-C2C of Grace Hopper supports coherent access) |
| Suitable work | Branchy, irregular, latency-sensitive | Regular, large-scale data parallelism |

The two are converging: CPUs widen their SIMD, add cores, and add matrix extensions (Intel AMX, Arm SME); GPUs enlarge their caches and support unified virtual addressing and on-demand page migration. The AMD MI300A and NVIDIA Grace Hopper, among others, package a CPU and a GPU together, accessing the same memory in a shared or coherent manner, which avoids data copies over PCIe.

## 20.6. Message-Passing Clusters and Warehouse-Scale Computers

### 20.6.1. Message Passing

Shared memory is hard to scale to thousands of processors: the coherence traffic and directory cost grow with scale, and a failure in the single system also stops the whole machine. The alternative is to give each processor its own private physical address space.

**Definition 20.6.1 (Message Passing)** The communication style in which each processor (node) can directly access only its own memory, and processors exchange data and synchronize by explicitly sending and receiving messages, is called **message passing**.

The **Message Passing Interface** (MPI) is the standard programming interface for message passing; the submission and running of jobs are in [4.11.11](/4.11.11). Message passing makes communication explicit: the programmer knows exactly what each communication costs, and there are no false sharing or coherence problems; the price is that rewriting a uniprocessor program as a message-passing program takes more effort, since all shared data must be partitioned beforehand and sent and received explicitly.

**Example 20.6.1** Compute the sum of $n$ numbers on a cluster of $p$ nodes.

The data have been distributed to the nodes beforehand. Each node first computes a local partial sum and then a reduction follows: in the first round the second half of the nodes send their partial sums to the first half, and the receivers add; the step is then repeated on the first half, and after $\log_2 p$ rounds node 0 holds the total. Each round takes the latency of one message plus one addition. MPI wraps this pattern into a collective operation:

```c
double local = 0.0;
for (long i = 0; i < n_local; i++)
    local += a_local[i];
double total;
MPI_Allreduce(&local, &total, 1, MPI_DOUBLE, MPI_SUM, MPI_COMM_WORLD);   // every rank gets the sum
```

`MPI_Allreduce` is the **all-reduce**; for large data volumes ring or tree algorithms make it bandwidth-optimal ([4.7.8](/4.7.8)).

### 20.6.2. Clusters

A **computing cluster** consists of many ordinary servers interconnected by a local area network, each running its own operating system. Compared with one large shared-memory machine, a cluster uses cheap standard components, is easy to scale, and a failure of one node does not affect the others (it can be replaced online); but communication between nodes goes through the I/O interconnect, with low bandwidth and high latency (microseconds, versus nanoseconds for an on-chip memory access), and the memory of each node can be used directly only by that node.

To reduce communication overhead, high-performance clusters use RDMA (remote direct memory access): the network adapter reads and writes user-space memory on another node directly, bypassing the operating-system kernels on both sides and data copies, with a latency of about 1–2 µs. The mainstream interconnects are InfiniBand (NDR 400 Gb/s, XDR 800 Gb/s), the Ethernet-based RoCE, and HPE Slingshot; in 2025 the Ultra Ethernet Consortium published an Ethernet transport specification aimed at AI and HPC. Supercomputers today are almost all clusters: El Capitan, Frontier, and Aurora at the top of the Top500 each consist of many thousands of CPU + GPU nodes. Each node of El Capitan has 4 AMD MI300As, and each MI300A packages 24 CPU cores and a GPU sharing 128 GB of HBM3: within a node memory is shared, and between nodes it is message passing.

### 20.6.3. Warehouse-Scale Computers

**Definition 20.6.2 (Warehouse-Scale Computer)** A data center consisting of tens of thousands to hundreds of thousands of servers, designed and managed as a single computer, and providing Internet services and cloud computing to a large number of users, is called a **warehouse-scale computer** (WSC).

A WSC is similar to an HPC cluster in hardware but differs in emphasis:

- the workload is mainly request-level parallel (search, social networks, cloud services); a large number of requests are independent of each other, and no parallel program needs to be written; it also runs batch processing such as MapReduce, and large-model training;
- cost is measured as total cost of ownership: the investment in servers, network, power supply, and cooling, plus the electricity bill; the efficiency of power and cooling is measured by PUE;
- the scale is so large that failure is the norm: servers and disks break every day, and software must tolerate faults through replication and retries;
- tail latency matters: a user request often has to wait for replies from hundreds of servers, and the slowest one determines the response time.

**Definition 20.6.3 (Power Usage Effectiveness)** The ratio of the total power of a data-center facility to the power of the IT equipment in it is called **power usage effectiveness** (PUE): $\mathrm{PUE} = P_{\text{facility}}/P_{\mathrm{IT}} \ge 1$.

The PUE of the data centers of large cloud providers is about 1.1, meaning that only about 10% of the electricity goes to power-delivery losses and cooling; ordinary enterprise server rooms are often above 1.5.

**Example 20.6.2** For a service, $1\%$ of the requests to each server take more than 1 s to answer. A user request visits 100 servers in parallel and waits for all replies. What is the probability that it takes more than 1 s?

If the servers are independent, the probability is $1 - 0.99^{100} \approx 63\%$. After fan-out, the rare slow response of a single server becomes the norm, so WSC software uses measures such as hedged requests (resending to another replica after waiting for a while) to control tail latency.

:::

The AI cluster for training large models is a new form of WSC: one cluster has tens of thousands to over a hundred thousand GPUs. It has two levels of network: within a rack, dedicated interconnects such as NVLink scale up, forming a shared-address domain with very high bandwidth; between racks, RDMA over InfiniBand or Ethernet scales out. **Tensor parallelism** is placed inside the former, and **data parallelism** spans the latter ([4.7.8](/4.7.8)).

## 20.7. Interconnection Network Topologies

The cores in a multicore chip and the nodes in a cluster must be connected by a network, and the topology of the network determines its performance and cost. Let the bandwidth of each link be 1:

**Definition 20.7.1 (Network Bandwidth and Bisection Bandwidth)** The sum of the bandwidths of all links in the network is called the **network bandwidth**, which measures the communication capability in the best case; the minimum, over all ways of dividing the nodes into two halves of equal size, of the sum of the bandwidths of the links crossing between the halves is called the **bisection bandwidth**, which measures the communication capability in the worst case. The maximum, over all pairs of nodes, of the length (number of hops) of the shortest path between them is called the **diameter** of the network.

Common topologies:

- bus ([4.10.16](/4.10.16)): all nodes share a single link, and both the total and the bisection bandwidth are 1;
- ring: each node is connected to its two neighbors; common inside multicore chips (Intel's early ring bus);
- 2D mesh and torus: nodes are arranged in a grid and connected to up, down, left, and right; a torus additionally joins the ends of every row and column. On-chip networks of multicore chips mostly use a 2D mesh (such as the mesh of Intel Xeon); Google clusters since TPU v4 use a 3D torus;
- hypercube ($n$-cube): $2^n$ nodes, with nodes whose numbers differ in exactly one bit connected;
- fully connected: there is a link between every pair of nodes;
- fat tree: the nodes sit at the leaves, and links closer to the root have larger bandwidth (using more switches in parallel) to maintain full bisection bandwidth. The leaf-spine network commonly used in data centers is a fat tree of two or three levels (a Clos network): a three-level fat tree built from $k$-port switches can connect $k^3/4$ hosts, 65536 for $k = 64$;
- dragonfly: switches are divided into groups, with full connectivity within a group and global links between every pair of groups, so that any two switches are separated by at most three hops ("local, global, local"), achieving a small diameter with few long-distance links (the Slingshot networks of Frontier and El Capitan).

![Five topologies: a ring of 8 nodes; a 4×4 2D mesh; a 4×4 2D torus (wrap-around links in blue); a 4-dimensional hypercube (corresponding vertices of two 3-dimensional cubes joined, in blue); a two-level leaf-spine fat tree](./plots/topologies.py)

**Example 20.7.1** Compare the number of links (that is, the total bandwidth), the bisection bandwidth, and the diameter of several topologies with $P = 64$ nodes.

| Topology | Links | Bisection bandwidth | Diameter |
|---|---|---|---|
| Bus | 1 | 1 | 1 |
| Ring | $P = 64$ | 2 | $P/2 = 32$ |
| $8 \times 8$ 2D mesh | $2 \times 8 \times 7 = 112$ | 8 | $2 \times 7 = 14$ |
| $8 \times 8$ 2D torus | $2P = 128$ | $2\sqrt{P} = 16$ | $2 \times 4 = 8$ |
| 6-dimensional hypercube | $P\log_2 P/2 = 192$ | $P/2 = 32$ | 6 |
| Fully connected | $P(P-1)/2 = 2016$ | $(P/2)^2 = 1024$ | 1 |

When a torus is cut in half, each row's cut crosses two links (one in the middle and one wrap-around link), so its bisection bandwidth is twice that of the mesh. The fully connected network has the best performance, but its number of links is proportional to $P^2$, so at large scale it can be used only among a small number of nodes; real systems compromise among the number of links, the number of switch ports, the wire length, and performance.

:::

Network performance also depends on things beyond the links: the software overhead of sending and receiving messages, the forwarding latency of switches, routing and congestion control, and the ability to offload protocol processing onto the network adapter (RDMA, in-network reduction for collective communication).

## 20.8. Evaluating Parallel Performance

### 20.8.1. Parallel Benchmarks

A **benchmark** for a parallel machine must answer two questions: how fast the machine is, and whether the measured speed represents real applications. Commonly used ones are:

| Benchmark | Content | Purpose |
|---|---|---|
| HPL (Linpack) | Solves a dense linear system; weak scaling allowed | Top500 ranking (published every June and November) |
| HPCG | Sparse conjugate gradient, memory-bound | Complements HPL and is closer to real scientific computing; the figure is usually only a few percent of HPL's |
| Green500 | HPL performance per watt | Energy-efficiency ranking |
| STREAM | Simple vector copy, scale, and add | Measures sustainable memory bandwidth |
| SPEC CPU rate, SPECpower | Many copies of programs running simultaneously; power under different loads | Throughput and energy efficiency of multicore servers |
| MLPerf (training, inference) | Trains or runs inference on a set of typical models to a specified quality target | Comparing AI systems |

HPL does $O(n^3)$ computation on $O(n^2)$ data, and by enlarging the matrix it can reach efficiency close to the peak, so what it measures is mainly peak arithmetic capability. In 2022 Frontier was the first to exceed 1 EFLOP/s ($10^{18}$ double-precision floating-point operations per second) on HPL; by 2025 the leader, El Capitan, was at about 1.7–1.8 EFLOP/s, and all of the top few were heterogeneous CPU + GPU systems. The top of the Green500 is at the level of 70 GFLOP/s/W, again occupied by GPU systems.

### 20.8.2. The Roofline Model

The gap between the peak arithmetic capability of a processor and its memory bandwidth keeps widening, and how fast a program can run often depends on how much computation it performs per byte read. The **roofline model** ([4.7.8](/4.7.8)) draws this on one chart: the horizontal axis is the **arithmetic intensity** $I$ of the program (floating-point operations per byte of DRAM/HBM traffic, flop/B), and the vertical axis is the attainable floating-point performance:

$$
P_{\text{attainable}} = \min\bigl(P_{\text{peak}},\ I \times B_{\text{peak}}\bigr),
\tag{20.3}
$$

where $B_{\text{peak}}$ is the memory bandwidth (measured with STREAM). On log-log axes, the left side is a "slope" of gradient 1 (memory-bound) and the right side is a horizontal "roof" (compute-bound), meeting at the ridge point $I^* = P_{\text{peak}}/B_{\text{peak}}$. The further right the ridge point lies, the higher the arithmetic intensity needed to exploit the arithmetic capability of the machine.

![Three rooflines (with approximate peaks as given by vendors): the FP64 of a server CPU, the FP64 Tensor Core and the BF16 Tensor Core of the H100, together with the arithmetic intensity of four typical kernels](./plots/roofline.py)

**Example 20.8.1** A server CPU has an FP64 peak of 10 TFLOP/s and 12-channel DDR5-6400 bandwidth of $12 \times 51.2 = 614\,\mathrm{GB/s}$; the H100 has an FP64 Tensor Core peak of 67 TFLOP/s and HBM bandwidth of 3.35 TB/s. Find the ridge points of the two, and the performance that DAXPY and $n \times n$ double-precision matrix multiplication can reach.

Ridge points: CPU $10000/614 \approx 16$ flop/B; H100 $67000/3350 = 20$ flop/B. The intensity of DAXPY is $1/12$, so at most $614/12 \approx 51$ GFLOP/s on the CPU and $3350/12 \approx 279$ GFLOP/s on the H100, both below $1\%$ of the peak, and the ratio of the two is exactly the ratio of the bandwidths. Matrix multiplication performs $2n^3$ operations; if each of the three matrices is read or written only once, the memory traffic is $3 \times 8n^2$ bytes and the intensity is $n/12$; for $n \ge 12 \times 20 = 240$ it passes the ridge point of the H100 and can reach the compute peak, provided that **loop tiling** makes the data really be read from DRAM only once. The ridge point of the BF16 Tensor Core is about $989/3.35 \approx 295$ flop/B, and the intensity of BF16 matrix multiplication is $2n^3/(3 \times 2n^2) = n/3$, which requires $n \gtrsim 900$.

:::

Below the roof one can also draw several "ceilings": the compute limit without SIMD or FMA (**fused multiply-add**), and the bandwidth limit without prefetching or across NUMA nodes. When a program lies on the slope, the direction of optimization is to raise the arithmetic intensity (tiling, operator fusion) or the achieved bandwidth; when it lies below the roof, the direction is vectorization, using FMA and Tensor Cores, and increasing instruction-level parallelism. A roofline can also be drawn separately for L1, L2, and HBM to judge at which level the bottleneck lies.

## 20.9. Domain-Specific Architectures

### 20.9.1. Motivation

Dennard scaling (constant power density as transistors shrink) ended around 2005, Moore's law has slowed, and the yearly performance gain of general-purpose processors has dropped from about 50% in the 1990s to single-digit percentages. A general-purpose processor spends much of its energy on instruction fetch, decode, out-of-order scheduling, and caches, and only a small part on actual computation. One way to keep improving performance and energy efficiency is to customize hardware for one class of applications.

**Definition 20.9.1 (Domain-Specific Architecture)** A processor architecture designed for an application domain (rather than a single program), programmable, and giving up generality in exchange for orders-of-magnitude gains in performance and energy efficiency within that domain, is called a **domain-specific architecture** (DSA).

A DSA usually follows several principles:

1. use dedicated on-chip memories (managed explicitly by software) to reduce data movement, instead of relying on caches;
2. invest the area saved in more arithmetic units or larger on-chip memories, rather than in microarchitectural optimizations such as branch prediction and out-of-order execution;
3. adopt the simplest form of parallelism that suits the domain best (SIMD, systolic arrays);
4. reduce data width and type to the minimum the domain needs (8-bit integers, BF16, FP8);
5. use a domain-specific programming language or framework (TensorFlow, PyTorch, and JAX mapped to the hardware by compilers).

The Tensor Cores of GPUs, the neural processing units (NPUs) in phones and PCs, video codecs, the data processing units (DPUs) on network cards, and accelerators on **field-programmable gate arrays** all follow this line of thought.

### 20.9.2. Systolic Arrays and the TPU

**Definition 20.9.2 (Systolic Array)** A regular array of many identical processing elements, each connected only to its neighbors, in which data advance one step between adjacent elements every clock cycle like the beating of a heart, and each element performs one operation on the data flowing through and passes it on to the next, is called a **systolic array** (H. T. Kung and Leiserson, 1978).

The benefits of a systolic array are that each datum is read from memory once but reused by many elements in the array, and that the elements are connected only by short neighbor wires with no global broadcast, so the array is easy to make large and fast. Compute $Y = XW$ ($W$ being $N \times N$) in the weight-stationary way. First load the element $w_{ij}$ of $W$ into element $(i, j)$ and keep it fixed. The $i$-th element $x_{ti}$ of the $t$-th row of $X$ enters row $i$ from the left, each row delayed by one more cycle than the previous ("diagonally"), and flows to the right; partial sums flow downward, and element $(i, j)$ performs one multiply-accumulate per cycle, $\text{psum} \leftarrow \text{psum} + x_{ti}\,w_{ij}$, so that what flows out at the bottom of column $j$ is $y_{tj} = \sum_i x_{ti}\,w_{ij}$.

![A 3×3 weight-stationary systolic array: weights are fixed in the elements, inputs enter diagonally from the left and flow to the right, partial sums flow downward, and each element performs one multiply-accumulate per cycle](./plots/systolic-array.py)

**Example 20.9.1** On an $N \times N$ weight-stationary systolic array, computing $Y = XW$ for $m$ rows takes how many cycles? What is the utilization of the array? What are they for $N = 256$ with $m = 256$ and with $m = 2048$ (ignoring the time to load the weights)?

$x_{ti}$ enters row $i$ in cycle $t + i$ and reaches element $(i, j)$ in cycle $t + i + j$; $y_{tj}$ is completed at element $(N-1, j)$ at time $t + (N - 1) + j$. The last result, $t = m - 1$ and $j = N - 1$, completes in cycle $m + 2N - 3$, so $m + 2N - 2$ cycles are needed in all. There are $mN^2$ multiply-accumulates in total and the array can do $N^2$ per cycle, so the utilization is $m/(m + 2N - 2)$. For $N = 256$, the utilization is $256/766 \approx 33\%$ for $m = 256$ and $2048/2558 \approx 80\%$ for $m = 2048$: a systolic array needs a large enough batch to amortize the time to fill and drain.

:::

**Definition 20.9.3 (Tensor Processing Unit)** The domain-specific accelerator designed by Google for neural-network inference and training, with a large systolic array at its core, is called the **tensor processing unit** (TPU).

The first-generation TPU (deployed in 2015, published in 2017) was an inference coprocessor on a PCIe card: a $256 \times 256$ systolic array of 8-bit integer multiply-accumulators (65536 MAC units) at 700 MHz, with a peak of $65536 \times 2 \times 0.7\,\mathrm{GHz} \approx 92$ TOPS; a 24 MiB unified buffer held the activations, and the weights were read from 8 GiB of DDR3. It had very few instructions (read host memory, read weights, matrix multiply, activate, write host memory), sent by the host CPU, and had no cache, branch prediction, or out-of-order execution. On the data-center inference workloads of the time, its performance per watt was more than an order of magnitude better than the CPUs and GPUs of the same period; its bottleneck was the DDR3 bandwidth of only about 34 GB/s, so most applications lay on the slope of the roofline, and all later generations therefore switched to HBM.

Later TPUs turned to training and large scale: v2/v3 introduced BF16 and HBM, with chips connected by a dedicated inter-chip interconnect into a 2D torus; v4 (2020) connected 4096 chips into a reconfigurable 3D torus with optical circuit switches; Trillium (v6e) in 2024 and the inference-oriented Ironwood (v7; about 4.6 PFLOP/s of FP8 and 192 GB of HBM per chip, 9216 chips in one pod) in 2025 continued to scale up. Other vendors have their own DSAs (AWS Trainium, Meta MTIA, Cerebras's wafer-scale processor, and so on), and the GPU, with its Tensor Cores and dedicated data-movement units, is itself increasingly a kind of DSA for matrix computation.

## Summary

| Topic | Key points |
|---|---|
| Difficulties | Amdahl's law (Eq. (20.1)): the serial part caps the speedup; Gustafson's law (Theorem 20.1.1): when the problem grows with the machine the speedup is nearly linear; strong and weak scaling (Definition 20.1.4); with unbalanced load the speedup is set by the slowest processor (Example 20.1.3) |
| Classification | Flynn's taxonomy (Definition 20.2.1): SISD, SIMD, MISD, MIMD; SPMD programming on MIMD |
| SIMD and vectors | Multimedia extensions write the width in the opcode; vector processors (Definition 20.2.2) use a vector length register, lanes, chaining, strided access and gather/scatter, and masking; RVV `vsetvli`, SEW, LMUL, strip mining (Example 20.2.1) |
| Hardware multithreading | Fine-grained, coarse-grained, SMT (Definition 20.3.2); SMT mixes instructions of several threads in the same cycle and raises throughput |
| Shared memory | UMA and NUMA (Definition 20.4.1); tree reduction and barriers (Example 20.4.1); coherence governs a single location, the consistency model governs the order across locations: SC, TSO, RVWMO, with `fence` and `.aq`/`.rl` to restore order; LR/SC (Definition 20.4.7) and AMO (Definition 20.4.8) |
| GPU | SIMT (Definition 20.5.1): grid, thread block, warp; the SM (Definition 20.5.2) hides HBM latency with fine-grained multithreading; occupancy (Example 20.5.1); branch divergence; shared memory and memory coalescing; Tensor Cores supply most of the compute with low-precision matrix multiply-accumulate |
| Clusters and WSC | Message passing (Definition 20.6.1) and MPI collectives; RDMA; request-level parallelism, PUE (Definition 20.6.3), and tail latency (Example 20.6.2) in WSCs; scale-up and scale-out of AI clusters |
| Networks | Network bandwidth, bisection bandwidth, and diameter (Definition 20.7.1); ring, mesh, torus, hypercube, fully connected, fat tree, dragonfly (Example 20.7.1) |
| Evaluation | HPL, HPCG, Green500, STREAM, SPEC, MLPerf; roofline: $P = \min(P_{\text{peak}}, I \times B)$, ridge point $I^* = P_{\text{peak}}/B$ (Example 20.8.1) |
| DSA | Dedicated memory, more arithmetic units, simple parallelism, low precision, domain languages; utilization $m/(m + 2N - 2)$ of a systolic array (Definition 20.9.2, Example 20.9.1); TPU |

## Questions

1. A program runs for 100 s on one core, and $95\%$ of it can be perfectly parallelized. (a) By Amdahl's law, what are the speedups on 16 cores and on infinitely many cores? (b) If the serial part is measured to be $5\%$ of the running time on 16 cores, what scaled speedup does Gustafson's law give? Why do the two results differ?

   **Answer** (a) $S(16) = 1/(0.05 + 0.95/16) = 1/0.109375 \approx 9.14$; $S(\infty) = 1/0.05 = 20$. (b) $S_{\mathrm{scaled}} = 0.05 + 0.95 \times 16 = 15.25$. The two answer different questions: in (a) the problem size is fixed, the serial 5 s stays the same while the parallel part is divided ever more finely, and the fraction of serial time grows with the number of cores; in (b) the $5\%$ is the fraction measured on 16 cores, for a problem that has already been scaled up, and running the same problem on a single core would take $0.05 + 0.95 \times 16$ time units.
2. Use RVV to implement `for (i = 0; i < n; i++) if (a[i] > 0) b[i] = a[i] * 2;` (32-bit integers). Describe the idea of the loop body and explain the role of the mask.

   **Answer** In each iteration: `vsetvli t0, a0, e32, m8, ta, mu` obtains `vl`; `vle32.v v8, (a1)` reads `a`; `vmsgt.vx v0, v8, x0` writes the result of `a[i] > 0` into the mask register `v0`; `vadd.vv v16, v8, v8, v0.t` computes $2a_i$ only for elements whose mask is 1; `vse32.v v16, (a2), v0.t` writes back only the elements whose mask is 1, leaving the other `b[i]` unchanged; then the pointers and the count are advanced by `vl`. The conditional statement becomes a branch-free masked operation with no control hazard; the price is that lanes whose mask is 0 idle. (`mu` is used here so that masked-off elements are not overwritten.)
3. A 4-issue out-of-order core running a single thread has an average IPC of 1.2, and $40\%$ of its cycles are fully stalled by last-level cache misses. Analyze what coarse-grained multithreading and SMT can each improve.

   **Answer** Coarse-grained multithreading can use only those $40\%$ fully stalled cycles: it switches to another thread (minus the cost of draining and refilling the pipeline), but it cannot use the issue slots left unfilled in the non-stalled cycles. SMT can both issue instructions of other threads in the stalled cycles and fill the remaining issue slots in ordinary cycles where the IPC is only 1–2, so the throughput gain is larger; but the two threads compete for caches, the reorder buffer, and functional units, and the speed of each thread alone drops.
4. Under RVWMO, a producer writes `data` and then `flag = 1`, and a consumer reads `data` after waiting for `flag == 1`. What outcome is possible without any fence? If the producer changes its write of `flag` to `amoswap.w.rl` and the consumer changes its read of `flag` to `lr.w.aq` (or an AMO with `.aq`), is a fence still needed?

   **Answer** Without a fence, the two stores may become visible to the consumer in the opposite order, and the consumer's two loads may also be reordered, so the consumer may see `flag = 1` but read the old `data` (the outcome `r1 = 1, r2 = 0` in the MP test). With a release write and an acquire read, no separate fence is needed: `.rl` guarantees that the earlier write of `data` becomes visible before the write of `flag`, and `.aq` guarantees that the later read of `data` is not moved before the read of `flag`. This is exactly the meaning of `store(memory_order_release)` and `load(memory_order_acquire)` in C++.
5. In a GPU kernel each thread handles one pixel: `if (pixel[i] > threshold) heavy(); else light();`, and the pixel values are random. Why is this inefficient? Give two improvements.

   **Answer** The 32 pixels of one warp fall randomly into the two branches, so almost every warp has to execute both the `heavy` and the `light` path one after the other; the execution time is about the sum of the two, and during `heavy` some lanes are idle. This is branch divergence. Improvements: (1) first split the pixels into two groups by the condition (for example, compact two index lists with a prefix sum), and then launch separate kernels or let each warp handle only one group, so that there is no divergence within a warp; (2) if `light` is a simplification of `heavy`, rewrite it in a branch-free form (use conditional select instructions, or unify both into the same computation flow) so that all threads execute the same instructions.
6. $P = 256$ nodes are connected by a $16 \times 16$ 2D torus and by an 8-dimensional hypercube, respectively. Compare the number of links, the bisection bandwidth, and the diameter; if the number of network ports per node is limited, which one scales more easily to $P = 65536$?

   **Answer** 2D torus: links $2P = 512$, bisection bandwidth $2\sqrt{P} = 32$, diameter $16/2 + 16/2 = 16$. 8-dimensional hypercube: links $P \log_2 P/2 = 1024$, bisection bandwidth $P/2 = 128$, diameter 8. The hypercube performs better, but the degree of each node is $\log_2 P$, so at $P = 65536$ every node needs 16 ports, and wiring the long links is hard; the torus always needs only 4 ports per node (6 for a 3D torus) and scales more easily, at the cost of a diameter and bisection bandwidth that grow more slowly. Real large systems mostly use a 3D torus (TPU), a fat tree, or a dragonfly network (switches with many ports, nodes attached by a single port).
7. (Open question) Use the roofline model to analyze: why is the decoding phase of large-model inference (generating one token per sequence at each step) memory-bound on a GPU? Why does increasing the batch size help?

   **Answer** Idea: each decoding step must read all the weights from HBM, and each weight is multiply-accumulated only once with each sequence in the current batch. With batch size $b$ and BF16 weights (2 B), each 2 B of weights read brings $2b$ operations, so the arithmetic intensity is about $b$ flop/B. At $b = 1$ the intensity is about 1, far to the left of the H100 BF16 ridge point (about 295), and performance is determined by the HBM bandwidth; increasing $b$ to a few hundred lets the same weight read be reused by more sequences, the intensity approaches the ridge point, and throughput grows almost linearly (until reading the KV cache and the memory capacity become the new limits). This is the starting point of techniques such as continuous batching and speculative decoding ([4.7.8](/4.7.8)).
