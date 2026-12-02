---
title: Cache Performance and Coherence
description: Write-through and write-back, dirty bits and write buffers, write allocate and no-write allocate; compulsory, capacity, conflict, and coherence misses; the effect of capacity, block size, and associativity on the miss rate; random, FIFO, LRU, and tree pseudo-LRU replacement; memory stall cycles, average memory access time, and local and global miss rates of multilevel caches; loop interchange and loop tiling; cache coherence on multicore processors, snooping and directory protocols, the MESI protocol, and false sharing; the modern cache hierarchy and the finite-state machine of a cache controller.
source_hash: f1a656002825
---

[4.10.12](/4.10.12) answered the first two of the four questions of the **memory hierarchy**: where a block is placed and how to find it. This chapter answers the last two, whom to replace on a miss and how to handle writes, and then analyzes quantitatively how the cache affects processor performance: where misses come from, how each design parameter changes the **miss rate**, why a **multilevel cache** is effective, and how a programmer can rewrite loops to reduce misses. Finally we discuss the new problem that multicore processors bring: each core has its own cache, and the several copies of the same data must be kept consistent. The replacement policies in this chapter and the page replacement of [4.11.4](/4.11.4) are two answers to the same problem at different levels; the **coherence protocol** is the hardware foundation on which the atomic operations and locks of [4.11.6](/4.11.6) work correctly.

## 13.1. Write Policies

A read does not change data, so the copy in the cache is always the same as that in **main memory**; a write may make the two inconsistent. The write policy decides when a modification is propagated to the next level.

### 13.1.1. Write Hits: Write-Through and Write-Back

**Definition 13.1.1 (Write-Through and Write-Back)** The policy that on a write hit updates both the cache and the next level of memory is called **write-through**; the policy that updates only the cache and writes the block back to the next level when it is replaced is called **write-back**. A write-back cache adds a **dirty bit** to each line: it is set to 1 once the line has been written, and on replacement only blocks whose dirty bit is 1 need to be written back.

| | Write-through | Write-back |
|---|---|---|
| Consistency | the next level is always up to date; strong consistency | the next level may be stale; the latest value is only in the cache |
| Write traffic to the next level | every write goes to the next level | written only when a dirty block is replaced; many writes to a block cause a single write-back |
| Replacement | overwrite directly, no write-back needed | a dirty block must be written back first, so the **miss penalty** may double |
| Hardware | simple, but needs a write buffer | needs dirty bits and a write-back path |
| Typical use | some L1 caches (writing to an on-chip L2) | most L1, L2, and L3 caches, and **virtual memory** |

The problem with write-through is that every write must wait for the next level.

**Definition 13.1.2 (Write Buffer)** A queue that holds data waiting to be written between the cache and the next level of memory is called a **write buffer**: the processor writes the data and address into the write buffer and continues executing, and the write buffer writes the data to the next level in the background.

A write buffer can only smooth short bursts: if the rate of writes stays above the rate at which the next level accepts writes, the write buffer fills up and the processor must stall. A write-back cache also often uses a write buffer to hold evicted dirty blocks, reading in the new block first and writing back the old one afterwards, which shortens the miss penalty. On a read miss, the write buffer must be checked for an updated copy of the same address.

**Example 13.1.1** A processor has a base CPI of 1, and $10\%$ of its instructions are stores; one write to main memory takes 100 cycles. With write-through and no write buffer, each instruction takes $0.1 \times 100 = 10$ extra cycles on average, so CPI $= 11$. Adding a write buffer does not help: one write is generated every 10 cycles on average, while main memory can complete only one write every 100 cycles, so the write buffer soon fills up. Write-through is therefore suitable only where the next level can accept writes fast enough (for example, an L1 writing through to an on-chip L2); the levels leading to main memory all use write-back.

:::

### 13.1.2. Write Misses: Write Allocate and No-Write Allocate

**Definition 13.1.3 (Write Allocate and No-Write Allocate)** On a write miss, reading the block into the cache first and then handling the access as a write hit is called **write allocate**; not reading the block into the cache and writing the data only to the next level is called **no-write allocate**.

Write allocate rests on **locality**: a block that has just been written is likely to be read or written again soon. No-write allocate suits data that is written but never read, such as zeroing a whole buffer or writing out a large piece of output, where reading in the block is a pure waste. The usual pairings are write-back with write allocate and write-through with no-write allocate. Modern processors also detect the case where a whole block is filled by consecutive writes (streaming writes) and do not read in the old block; the non-temporal store instructions of x86 let software bypass the cache explicitly.

## 13.2. Classification of Misses

**Definition 13.2.1 (The 3C Model)** By the cause of the miss, cache misses fall into three classes:

- A **compulsory miss**, also called a cold-start miss, is the miss that necessarily occurs on the first access to a block and cannot be avoided even if the cache were infinitely large.
- A **capacity miss** occurs when the blocks a program uses over a period of time (the **working set**) exceed the capacity of the cache, so that a block is evicted and then accessed again.
- A **conflict miss** occurs when the cache still has free or usable lines, but because of the restriction of the mapping scheme several blocks compete for the same set and evict one another.

The three classes can be told apart exactly by simulation: the misses of an infinitely large cache with the same block size are the compulsory misses; the extra misses of a fully associative LRU cache of the same capacity count as capacity misses; and the further extra misses of the real cache over the fully associative cache count as conflict misses. Multiprocessors have a fourth class:

**Definition 13.2.2 (Coherence Miss)** A miss caused by an access to a block in one core's cache that was invalidated because another core (or a DMA device) wrote the same block is called a **coherence miss**.

| Miss | Cause | Remedy | Side effect of the remedy |
|---|---|---|---|
| Compulsory | first access | larger blocks, prefetching | large blocks raise the miss penalty; inaccurate prefetching pollutes the cache |
| Capacity | working set exceeds capacity | larger capacity; rewrite the program to shrink the working set (§13.6) | longer **hit time**, higher cost |
| Conflict | several blocks map to the same set | higher associativity; victim cache; change the data layout (padding) | longer hit time, more power |
| Coherence | another core or device wrote the same block | avoid shared writes, eliminate false sharing (§13.7.4) | — |

Compulsory misses form a small fraction when the program makes enough accesses; **cache prefetching** fetches the next block to be used before it is needed by predicting it (for example, by detecting an access sequence with a fixed stride), and can also hide part of the compulsory misses.

## 13.3. Parameters Affecting the Miss Rate

### 13.3.1. Capacity

The larger the capacity, the fewer the capacity misses and the higher the **hit rate**; but a larger cache has a longer hit time and more area and power, so the capacity of each level is a trade-off between hit time and miss rate: L1 is small and fast, and L2 and L3 are each larger than the one before. The hit rate saturates as capacity grows, and once the capacity exceeds the working set of the program, further increases bring little benefit.

### 13.3.2. Block Size

The effect of block size on the miss rate has two sides:

- With somewhat larger blocks, more adjacent data is loaded at a time, **spatial locality** is better exploited, and compulsory misses decrease.
- When blocks are too large, a cache of fixed capacity has too few blocks; many blocks of which only a small part is used occupy space, **temporal locality** cannot be exploited, and the miss rate rises instead. Moreover, the larger the block, the larger the miss penalty (the time to transfer the whole block).

The miss rate therefore first falls and then rises with block size, and the smaller the capacity, the smaller the optimal block; the optimum for the **average memory access time** is smaller still, because the miss penalty grows with the block. Caches at all levels of modern processors generally use 64 B blocks, a balance between the **burst transfer** of DRAM ([4.10.11](/4.10.11)) and spatial locality.

### 13.3.3. Associativity

The higher the associativity, the fewer the conflict misses, but the more comparators and the slower the way selection, which increases hit time and power. As a rule of thumb, a direct-mapped cache of capacity $N$ and a two-way set-associative cache of capacity $N/2$ have about the same miss rate; the improvement from direct mapped to two-way and four-way is clear, and beyond 8 ways it is already small.

![Left: the miss rate first falls and then rises with block size, rising earlier for smaller capacities; right: the 3C decomposition of the miss rate (direct mapped) and the total miss rates of two-way and four-way set-associative caches; associativity eliminates only conflict misses. Both panels come from simulating synthetic access sequences and only illustrate trends](./plots/miss-rate-parameters.py)

## 13.4. Replacement Policies

Direct mapping leaves no choice; on a miss with a full set, a set-associative or fully associative cache must decide which line of the set to evict.

**Definition 13.4.1 (Cache Replacement Policy)** Commonly used replacement policies are:

- Random: choose a line with a pseudo-random number.
- First in, first out (FIFO): evict the line loaded earliest, whether or not it has been accessed recently.
- LRU (least recently used): evict the line that has gone unaccessed for the longest time.

LRU best matches locality and usually gives the highest hit rate; it is the same idea as **LRU** page replacement in [4.11.4](/4.11.4). But the hardware must update the ordering information on every access (not only on misses): exact LRU for $E$ ways must record one of $E!$ orderings, needing at least $\lceil \log_2 E! \rceil$ bits per set (5 bits for 4 ways, 16 bits for 8 ways), and the update logic is complex. For two ways one bit suffices; with more ways, approximations are used. Random replacement is the simplest to implement, and at high associativity its hit rate differs little from LRU; FIFO is also simple to implement, but may evict a block that is still in frequent use.

**Definition 13.4.2 (Pseudo-LRU)** The method of approximating LRU with $E - 1$ bits arranged as a complete binary tree ($E$ a power of 2) is called tree **pseudo-LRU**: each internal node of the tree has one bit that points to the subtree containing the next line to evict; on each access to a line, the bits along the path from the root to that line are set to point to the other side; on replacement, one walks from the root following the bits to a leaf and evicts that line.

**Example 13.4.1** For a 4-way set-associative cache, 3 bits: $b_0$ is the root ($0$ means the victim is in ways 0 and 1, $1$ means it is in ways 2 and 3), $b_1$ distinguishes way 0 from way 1, and $b_2$ distinguishes way 2 from way 3 ($0$ points to the way with the smaller number). On an access to way $w$, the bits are set to point away from $w$:

| Access | $b_0$ | $b_1$ | $b_2$ | Exact LRU order (oldest to newest) |
|---|---|---|---|---|
| initial | 0 | 0 | 0 | |
| A loaded into way 0 | 1 | 1 | 0 | A |
| B loaded into way 1 | 1 | 0 | 0 | A B |
| C loaded into way 2 | 0 | 0 | 1 | A B C |
| D loaded into way 3 | 0 | 0 | 0 | A B C D |
| access A (way 0) | 1 | 1 | 0 | B C D A |

Now a miss occurs and E must be loaded: pseudo-LRU walks from the root with $b_0 = 1$ to the right subtree, and $b_2 = 0$ leads to way 2, so it evicts C; exact LRU would evict B. Pseudo-LRU guarantees that the evicted line is not the most recently accessed one, but not necessarily the least recently accessed; its hardware needs only $E - 1$ bits and very simple update logic, and it is widely used in the L1 and L2 caches of modern processors. Accesses to a last-level cache have already been filtered by the levels above and have weak locality, so policies more robust to scanning accesses are often used there (for example, algorithms of the RRIP family based on re-reference interval prediction).

:::

## 13.5. Cache Performance

### 13.5.1. Memory Stall Cycles

If the cache hit time is counted as part of the normal execution of the **pipeline**, the extra time caused by misses is the memory stall:

$$
\text{CPU time} = (\text{CPU execution cycles} + \text{memory stall cycles}) \times \text{clock cycle time},
$$
$$
\text{memory stall cycles} = \text{instruction count} \times \frac{\text{misses}}{\text{instruction}} \times \text{miss penalty} = \text{memory accesses} \times \text{miss rate} \times \text{miss penalty}.
$$
(The time to write back dirty blocks in a write-back cache and the stalls caused by a full write buffer should also be counted; the examples below ignore them.) The actual **CPI** then equals the CPI without misses plus the stall cycles per instruction.

**Example 13.5.1** On a certain processor, a program has a base CPI of 1.0 (when all accesses hit); the instruction cache miss rate is $2\%$, the data cache miss rate is $5\%$, loads and stores make up $36\%$ of the instructions, and the miss penalty is 100 cycles in both cases. The stall cycles per instruction are

$$
\underbrace{0.02 \times 100}_{\text{instruction fetch}} + \underbrace{0.36 \times 0.05 \times 100}_{\text{data}} = 2 + 1.8 = 3.8,
$$
so CPI $= 4.8$. If the cache never missed, the processor would be $4.8$ times faster.

Now double the clock frequency while leaving the memory system unchanged: the access time of main memory is unchanged in nanoseconds, the miss penalty becomes 200 cycles, the stall cycles become $7.6$, and CPI $= 8.6$. The ratio of the time per instruction of the old and new designs is $4.8\,T : 8.6\,(T/2) = 4.8 : 4.3$, only $1.12$ times faster. This is **Amdahl's law** at work on the memory system: the faster the processor, the larger the share of memory stalls, and the more the gain is cancelled.

:::

Memory stalls can be reduced in three ways: lower the miss rate (capacity, associativity, block size, software optimization), reduce the miss penalty (multilevel caches, critical word first, write buffers), and shorten the hit time (a small, simple L1). The average memory access time ([4.10.12](/4.10.12)) combines them: $\mathrm{AMAT} = t_{\mathrm{hit}} + m \times t_{\mathrm{penalty}}$.

### 13.5.2. Multilevel Caches

The main means of narrowing the speed gap between the processor and DRAM is to add levels of cache: on an L1 miss the larger L2 is consulted first, and only an L2 miss goes to L3 or main memory, so the miss penalty of L1 drops from hundreds of cycles to a dozen or so.

**Definition 13.5.1 (Multilevel Cache; Local and Global Miss Rates)** An organization with two or more levels of cache between the processor and main memory is called a **multilevel cache**. For a given level, its number of misses divided by the number of accesses reaching that level is called the **local miss rate**, and divided by the total number of memory accesses issued by the processor is called the **global miss rate**.

The average memory access time of a two-level cache is

$$
\mathrm{AMAT} = t_{\mathrm{L1}} + m_{\mathrm{L1}} \bigl( t_{\mathrm{L2}} + m_{\mathrm{L2}} \times t_{\mathrm{mem}} \bigr),
$$
where $m_{\mathrm{L2}}$ is the local miss rate of L2; the global miss rate of L2 is $m_{\mathrm{L1}} \times m_{\mathrm{L2}}$. L2 sees only the accesses that missed in L1, whose locality has already been filtered out by L1, so the local miss rate of L2 is often high and L2 looks "ineffective"; L2 should be evaluated by its global miss rate.

**Example 13.5.2** The processor runs at 5 GHz (cycle time 0.2 ns), has a base CPI of 1.0, and averages 0.03 L1 misses per instruction; the main memory access time is 80 ns, or 400 cycles. Without an L2,

$$
\mathrm{CPI} = 1.0 + 0.03 \times 400 = 13.
$$
Adding an L2 with a hit time of 4 ns (20 cycles) that reduces the misses reaching main memory to 0.01 per instruction on average (global):

$$
\mathrm{CPI} = 1.0 + 0.03 \times 20 + 0.01 \times 400 = 1.0 + 0.6 + 4.0 = 5.6,
$$
which is $13 / 5.6 \approx 2.3$ times faster. The local miss rate of L2 is $0.01 / 0.03 \approx 33\%$: although a third of the L2 accesses miss, it still more than doubles performance.

:::

**Example 13.5.3** L1 has a hit time of 4 cycles and a miss rate of $5\%$; L2 has a hit time of 14 cycles and a local miss rate of $20\%$; main memory takes 300 cycles. $\mathrm{AMAT} = 4 + 0.05 \times (14 + 0.2 \times 300) = 4 + 0.05 \times 74 = 7.7$ cycles; without L2 it is $4 + 0.05 \times 300 = 19$ cycles. The global miss rate of L2 is $0.05 \times 0.2 = 1\%$.

:::

The levels of a multilevel cache have different goals: L1 aims for a short hit time, with small capacity, split into instruction and data caches, and moderate associativity; L2 and L3 aim for a low miss rate, with large capacity, high associativity, and unified storage of instructions and data, and the L3 shared by the cores also handles data exchange between cores. There are three relationships between the contents of the levels:

| Relationship | Meaning | Advantages and disadvantages |
|---|---|---|
| Inclusive | every block of the upper level is also in the lower level | coherence checks need only consult the last level; but blocks are stored twice, wasting capacity, and when the last level evicts a block it must also invalidate the copies in the upper levels |
| Exclusive | a block is in only one level | the largest total effective capacity; blocks move between levels more often |
| Non-inclusive non-exclusive (NINE) | no guarantee | a compromise, often paired with a separate directory (snoop filter) to maintain coherence |

For example, the L3 of the AMD Zen series mainly holds blocks evicted from L2, is nearly exclusive, and is called a victim cache; Intel's server processors have made L3 non-inclusive since Skylake-SP.

## 13.6. Cache-Aware Program Optimization

The miss rate depends not only on the hardware but also on the order in which a program accesses data. A compiler or programmer can reorder the computation without changing the result to improve locality.

### 13.6.1. Loop Interchange

When a two-dimensional array is stored in **row-major order**, the inner loop should traverse the last subscript (the simulation of [4.10.12](/4.10.12)). The triple loop of matrix multiplication $C = AB$ ($n \times n$ matrices of `double`, with 8 elements per 64 B block) has 6 orderings, which fall into three classes by the access pattern of the inner loop. Let $n$ be large enough that a row of data does not fit in the cache, and count the average misses per iteration of the inner loop:

```c
/* ijk: inner loop walks a row of A and a column of B */
for (i = 0; i < n; i++)
    for (j = 0; j < n; j++) {
        double sum = 0.0;
        for (k = 0; k < n; k++)
            sum += A[i][k] * B[k][j];
        C[i][j] = sum;
    }

/* ikj: inner loop walks a row of B and a row of C */
for (i = 0; i < n; i++)
    for (k = 0; k < n; k++) {
        double r = A[i][k];
        for (j = 0; j < n; j++)
            C[i][j] += r * B[k][j];
    }
```

| Loop order | Inner-loop access | A | B | C | Misses per iteration |
|---|---|---|---|---|---|
| `ijk`, `jik` | A by row, B by column | $1/8$ | $1$ | $0$ | $1.125$ |
| `ikj`, `kij` | B and C by row | $0$ | $1/8$ | $1/8$ | $0.25$ |
| `jki`, `kji` | A and C by column | $1$ | $0$ | $1$ | $2$ |

The three classes perform the same amount of arithmetic, yet the number of misses differs by a factor of 8, and the running times on large matrices differ by a comparable amount. The transformation that changes the nesting order of loops to improve the access pattern is called loop interchange.

### 13.6.2. Loop Tiling

Even in the `ikj` order, computing each row of $C$ scans the entire $B$; when $B$ does not fit in the cache, each of its blocks is loaded over and over.

**Definition 13.6.1 (Loop Tiling)** The transformation that partitions the iteration space of a loop into small tiles, so that the data used by each tile's computation can stay in the cache together and be fully reused before being evicted, is called **loop tiling**, also known as blocking.

```c
/* tiled matrix multiplication, tile size T: three T x T tiles should fit in the cache */
for (ii = 0; ii < n; ii += T)
    for (kk = 0; kk < n; kk += T)
        for (jj = 0; jj < n; jj += T)
            for (i = ii; i < ii + T && i < n; i++)
                for (k = kk; k < kk + T && k < n; k++) {
                    double r = A[i][k];
                    for (j = jj; j < jj + T && j < n; j++)
                        C[i][j] += r * B[k][j];
                }
```

Choose $T$ so that one $T \times T$ tile each of $A$, $B$, and $C$ fits in the cache at the same time: $3T^2 \times 8\,\mathrm{B} \le 32\ \mathrm{KiB}$ gives $T \le 36$, so take $T = 32$. Each tile multiplication loads three tiles, about $3T^2/8$ misses, and there are $(n/T)^3$ of them, so the total is about $3n^3/(8T) \approx 0.012\,n^3$ misses, against about $0.25\,n^3$ for `ikj`, roughly 20 times fewer. Real numerical linear algebra libraries (BLAS, which NumPy's matrix multiplication calls, see [4.4.7](/4.4.7)) tile successively for the registers, L1, L2, and L3 and combine this with vector instructions, bringing matrix multiplication close to the peak arithmetic throughput of the processor.

## 13.7. Multicore Processors and Cache Coherence

### 13.7.1. The Coherence Problem

Each core of a multicore processor has a private L1 and L2, so the same block of main memory may have copies in the caches of several cores at once. If core 0 modifies its copy and core 1 still reads the old value from its own cache, the program goes wrong. **DMA** devices that read and write main memory directly raise the same problem.

**Definition 13.7.1 (Cache Coherence)** When several processors (cores) each cache data of a shared memory, the memory system is called coherent if the following conditions hold for every memory location, and the mechanism that maintains this property is called **cache coherence**:

1. After processor $P$ writes location $X$ and then reads $X$, with no write to $X$ by another processor in between, the read returns the value written by $P$.
2. After one processor writes $X$, another processor reads $X$; if the two are separated by a sufficiently long time and there is no other write in between, the read returns the written value (writes eventually become visible to other processors).
3. Writes to the same location are serialized: all processors see the writes to $X$ in the same order.

Coherence concerns only a single location. In what order reads and writes to different locations appear to other cores is a question for the *memory consistency model*: RISC-V specifies the weak memory ordering RVWMO, and programs constrain ordering with the `fence` instruction and **atomic operations** with acquire/release semantics ([4.11.6](/4.11.6)).

The basic way to maintain coherence is that before a core writes a block, the copies of that block in other cores are invalidated (write-invalidate); when other cores later access it, they miss and obtain the data from wherever the latest value is. The other approach is write-update, which broadcasts the new value to all copies; because of its heavy traffic it is rarely used today. The hardware must know which caches hold a copy of a block, and there are two kinds of approach:

**Definition 13.7.2 (Snooping and Directory Protocols)** A coherence protocol in which each cache controller watches (snoops) all memory transactions on a shared bus or broadcast network and changes the state of its local blocks according to the reads and writes of other cores is called a **snooping protocol**; a protocol in which a directory entry is kept for every block at the memory (or in the last-level cache), recording which caches hold a copy of it and in what state, so that invalidation or forwarding requests are sent only to those caches, is called a **directory protocol**.

Snooping protocols are simple but every miss must be broadcast, which suits systems with few cores connected by a bus or ring; directory protocols avoid broadcasts and scale to tens or hundreds of cores, which is the approach of large multicore and multi-socket servers. Modern multicore chips often combine the two: on a chip, snoop filters or directories in the last-level cache record the copies in the private caches, and between chips a directory or broadcast is used.

### 13.7.2. The MESI Protocol

**Definition 13.7.3 (MESI Protocol)** A write-invalidate protocol in which each cache line is in one of the following four states is called the **MESI protocol**:

- Modified (M): the block has been modified by this core and differs from main memory; only this cache has a copy, and it is responsible for supplying the data when another core needs it or for writing it back on replacement.
- Exclusive (E): the block is the same as in main memory, and no other cache has a copy.
- Shared (S): the block is the same as in main memory, and other caches may also have copies.
- Invalid (I): the line holds no valid data (it was never loaded or has been invalidated).

The processor's reads and writes and the transactions snooped on the bus cause state transitions. Let the **bus transactions** be BusRd (read a block), BusRdX (read for write, which also invalidates other copies), BusUpgr (a shared copy is already held; request to invalidate the other copies), and Flush (write the modified block back or supply it directly to the requester).

| Current state | Local read | Local write | Snooped BusRd | Snooped BusRdX / BusUpgr |
|---|---|---|---|---|
| M | hit, M | hit, M | Flush, → S | Flush, → I |
| E | hit, E | hit, → M (no bus transaction) | → S | → I |
| S | hit, S | BusUpgr, → M | S | → I |
| I | BusRd; → S if another core has a copy, otherwise → E | BusRdX, → M | I | I |

```mermaid
stateDiagram-v2
    I --> E: local read, no other copy (BusRd)
    I --> S: local read, other copies exist (BusRd)
    I --> M: local write (BusRdX)
    E --> M: local write (no bus transaction)
    S --> M: local write (BusUpgr)
    M --> S: snooped BusRd (Flush)
    E --> S: snooped BusRd
    M --> I: snooped BusRdX (Flush)
    E --> I: snooped BusRdX
    S --> I: snooped BusRdX / BusUpgr
```

The E state is the improvement of MESI over the simpler MSI protocol: private data read in by a single-threaded program is in E, and a later write to it can go directly to M, without issuing a bus transaction to invalidate copies that do not exist.

**Example 13.7.1** Two cores access the same block X in turn, initially in neither cache:

| Operation | Bus transaction | Core 0 | Core 1 | X in main memory |
|---|---|---|---|---|
| core 0 reads X | BusRd | E | I | up to date |
| core 1 reads X | BusRd | S | S | up to date |
| core 0 writes X | BusUpgr | M | I | stale |
| core 1 reads X | BusRd; core 0 Flush | S | S | up to date (written back) |
| core 1 writes X | BusUpgr | I | M | stale |

The miss of core 1 in step 4 is a coherence miss: its copy was invalidated in step 3.

:::

MESI has several variants. MOESI (used by AMD) adds an Owned (O) state: a modified block can be shared with other cores without being written back to main memory immediately, and the owner is responsible for supplying the data and for the eventual write-back; MESIF (used by Intel) adds a Forward (F) state, which designates which of several sharers responds to a read request, avoiding simultaneous replies from all of them.

### 13.7.3. Coherence and Synchronization

The coherence protocol is the basis of **atomic operations**: atomic instructions of RISC-V such as `lr.w`/`sc.w` and `amoadd.w` (on which the locks of [4.11.6](/4.11.6) are built) keep the block in state M exclusively in this core during execution, and accesses by other cores wait until it completes, so the read-modify-write cannot be interrupted. The repeated reads of a **spinlock** hit in the local cache (state S) and generate no bus traffic; only when the lock is released (written) are invalidations and one miss caused. This is why "read first, then try" (test-and-test-and-set) is better than looping directly on an atomic exchange.

### 13.7.4. False Sharing

Coherence is maintained per block, not per variable.

**Definition 13.7.4 (False Sharing)** When **threads** on different cores access different variables that happen to lie in the same cache block, a write by one core to its own variable invalidates the copies of the whole block in other cores, so the block is passed back and forth between cores; this phenomenon is called **false sharing**.

```cpp
#include <atomic>
#include <thread>

struct Counters {
    std::atomic<long> a;   // written by thread 1
    std::atomic<long> b;   // written by thread 2, same 64-byte block as a
};

struct PaddedCounters {
    alignas(64) std::atomic<long> a;   // each counter in its own block
    alignas(64) std::atomic<long> b;
};

template <class C>
void run(C& c) {
    std::thread t1([&] { for (int i = 0; i < 100000000; i++) c.a++; });
    std::thread t2([&] { for (int i = 0; i < 100000000; i++) c.b++; });
    t1.join();
    t2.join();
}
```

The two threads share nothing logically, but with `Counters` every `c.a++` must fetch the block from the other core and invalidate the other core's copy, and it is often several times slower than with `PaddedCounters`. The remedy is to align and pad the data that each thread writes frequently to the block size (C++17 provides the constant `std::hardware_destructive_interference_size`), or to have each thread accumulate in a local variable and merge only at the end.

## 13.8. A Real Example and the Cache Controller

### 13.8.1. The Cache Hierarchy of a Modern Processor

Take the 2008 Intel Core i7 (Nehalem) as a historical reference: each core has a 32 KiB, 8-way L1 instruction cache and data cache with a 4-cycle access; each core has a 256 KiB, 8-way unified L2 with 10 cycles; 4 cores share an 8 MiB, 16-way L3 with 40–75 cycles; the block size at every level is 64 B. This structure has been kept to this day, with larger capacities at each level:

| Level | Order of magnitude in contemporary general-purpose processors |
|---|---|
| L1 instruction / data | 32–64 KiB per core, 8–12 ways, 4–5 cycles; split, write-back (in some designs L1 is write-through to L2) |
| L2 | 1–3 MiB per core, 8–16 ways, about 12–17 cycles; unified |
| L3 | shared by cores, tens of MiB, about 40–70 cycles; distributed as slices, one per core, over the on-chip interconnect |
| Stacked cache | extra SRAM dies stacked vertically on the processor die, for example AMD's 3D V-Cache adds 64 MiB to L3 |

Some Arm processors (for example, the Apple M series) use 128 B blocks and larger L1 caches (128 KiB of L1 data cache on the big cores), which is related to their use of 16 KiB pages ([4.10.14](/4.10.14)).

### 13.8.2. The Finite-State Machine of a Cache Controller

Handling a cache miss takes several cycles, and exchanging data with main memory involves waiting, so the controller is a **finite-state machine**. A simple controller for a write-back, write-allocate, blocking cache has four states:

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> CompareTag: processor issues a valid read or write request
    CompareTag --> Idle: hit (set dirty bit on a write), signal the processor ready
    CompareTag --> Allocate: miss, the block to be replaced is clean
    CompareTag --> WriteBack: miss, the block to be replaced is dirty
    WriteBack --> WriteBack: memory not ready
    WriteBack --> Allocate: old block written back
    Allocate --> Allocate: memory not ready
    Allocate --> CompareTag: new block read in, fill in tag and valid bit
```

- Idle: wait for a valid request from the processor.
- Compare Tag: compare tags and check the **valid bit**; on a hit, complete the read or write (set the dirty bit on a write) and return to Idle.
- Write-Back: write the dirty old block back to main memory and wait for memory to finish.
- Allocate: read the new block from main memory, and return to Compare Tag when done, where it is certain to hit.

This is the same method of implementing multicycle control with a finite-state machine as in [4.10.7](/4.10.7); real processors use non-blocking controllers that handle several misses at once and combine them with the state machine of the coherence protocol.

## Summary

| Topic | Key points |
|---|---|
| Write policies | write hit: write-through (with a write buffer) or write-back (with dirty bits); write miss: write allocate or no-write allocate; the usual pairing is write-back with write allocate |
| Miss classification | Definition 13.2.1: compulsory, capacity, conflict; on multicores add coherence misses (Definition 13.2.2) |
| Parameters | capacity ↑: capacity misses ↓, hit time ↑; block size: miss rate first falls then rises, miss penalty ↑; associativity ↑: conflict misses ↓, hit time ↑ |
| Replacement | random, FIFO, LRU; exact LRU needs $\lceil \log_2 E!\rceil$ bits, tree pseudo-LRU only $E - 1$ bits |
| Performance | CPI $=$ base CPI $+$ misses per instruction $\times$ miss penalty; $\mathrm{AMAT} = t_{\mathrm{L1}} + m_{\mathrm{L1}}(t_{\mathrm{L2}} + m_{\mathrm{L2}}\,t_{\mathrm{mem}})$; judge L2 by the global miss rate |
| Multilevel cache | L1 small and fast, split instruction and data; L2 and L3 large, highly associative, unified; inclusive, exclusive, non-inclusive |
| Software optimization | loop interchange (inner loop over contiguous addresses); loop tiling (three tiles fit in the cache) |
| Coherence | the three conditions of Definition 13.7.1; write-invalidate; snooping and directories; the four MESI states, with E saving the bus transaction when writing private data; MOESI, MESIF |
| False sharing | different variables in one block invalidate each other on writes; align and pad to the block size |
| Controller | four-state FSM: Idle, Compare Tag, Write-Back, Allocate |

## Questions

1. In a write-back cache, $30\%$ of the replaced blocks are dirty, reading a block from main memory takes 100 cycles, and writing a block back also takes 100 cycles. Without a write buffer, what is the average miss penalty? What if a write buffer holds the evicted dirty block (read the new block first, write back in the background)?

   **Answer** Without a write buffer, a dirty block must be written back before the new one is read in, so the average miss penalty is $100 + 0.3 \times 100 = 130$ cycles. With a write buffer, as long as the buffer is not full the processor waits only for the new block to be read in, so the miss penalty is about 100 cycles; the write-back proceeds in the background but still consumes main memory bandwidth.
2. A program has a miss rate of $3\%$ on a 32 KiB, 4-way set-associative cache, $2.2\%$ on a 32 KiB fully associative LRU cache, and $0.5\%$ on an infinitely large cache (same block size). Find the miss rate attributable to each of the three classes of misses.

   **Answer** Compulsory misses $0.5\%$; capacity misses $2.2\% - 0.5\% = 1.7\%$; conflict misses $3\% - 2.2\% = 0.8\%$.
3. Why does a high local miss rate for L2 not mean that L2 is useless? Explain with the data of Example 13.5.2.

   **Answer** L2 receives only the accesses that missed in L1, whose locality L1 has already exploited, so the local miss rate is naturally high. L2 should be judged by how much it reduces the accesses reaching main memory: in Example 13.5.2 the local miss rate of L2 is $33\%$, but it reduces the main-memory accesses per instruction from 0.03 to 0.01 and CPI from 13 to 5.6.
4. Under the MESI protocol, core 0 reads X, core 0 writes X, core 1 writes X, and core 0 reads X. Give the state of X in the two cores and the bus transaction after each step.

   **Answer** Core 0 reads: BusRd, there is no other copy, and core 0 is in E. Core 0 writes: E → M, with no bus transaction. Core 1 writes: BusRdX; core 0 snoops it, does a Flush, and becomes I, and core 1 is in M. Core 0 reads: BusRd; core 1 does a Flush and becomes S, and core 0 is in S (main memory is updated).
5. Two threads increment `cnt[0]` and `cnt[1]` of the array `long cnt[2]` respectively, $10^8$ times each. Why might this be slower on a multicore than a single thread doing the two increments one after the other? How can it be fixed?

   **Answer** `cnt[0]` and `cnt[1]` are adjacent and lie in the same 64 B block, which is false sharing: every write invalidates the block in the other cache and fetches the block from the other core, so each increment becomes an inter-core transfer (tens to over a hundred cycles), whereas the single thread's increments hit in L1. The fix is to place the two counters in different blocks (for example, a struct with `alignas(64)`, or 56 bytes of padding between them), or to have each thread accumulate in a local variable and write its result once at the end.
6. (Open-ended) Using the simulator of §12.6 in [4.10.12](/4.10.12), compare the miss rates of LRU, FIFO, and random replacement in a 4-way set-associative cache on some access sequence, and construct a sequence on which LRU is much worse than random replacement.

   **Answer** Idea: removing `move_to_end` from `access` gives FIFO; random replacement chooses the tag to delete with `random.choice`. The typical sequence on which LRU does worst is a loop over a set of blocks slightly larger than the cache; for example, with a fully associative cache of 4 lines, loop over blocks 0–4: LRU evicts exactly the block that will be used next every time, giving a miss rate of $100\%$, while random replacement has some chance of keeping the block needed next and a markedly lower miss rate. This is exactly why last-level caches adopt replacement policies more robust to scans.
