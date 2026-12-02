---
title: Cache Organization
description: "Basic principles of the cache: blocks, hits and misses, hit rate, miss penalty, and average memory access time, and the four questions every level must answer; address partitioning, hardware, step-by-step access examples, and bit counts for direct-mapped, fully associative, and set-associative mapping; the cache read path and how a cache attaches to the system; a Python set-associative cache simulator comparing the miss rates of row-major and column-major traversal."
source_hash: 8309d5bddee6
---

[4.10.11](/4.10.11) described the speed gap between the processor and DRAM **main memory**, and the idea of bridging it with a **memory hierarchy**: programs exhibit **locality**, so if the most recently used contents are kept in a small, fast memory, most accesses complete at nearly the speed of that memory. The layer between the processor and main memory is the cache. It is managed entirely by hardware and is transparent to the programmer, but the way a program accesses memory strongly affects how well it works. This chapter discusses how a cache is organized: where a block of main memory is placed in the cache, how to tell whether the requested data is in the cache, and what hardware is required. [4.10.13](/4.10.13) then discusses write policies, the classification of misses, performance calculations, and coherence on multicore processors. The **virtual memory** of [4.10.14](/4.10.14) applies the same idea between main memory and secondary storage.

## 12.1. Basic Principles of the Cache

### 12.1.1. Locality and the Cache

**Locality** ([4.3.8](/4.3.8)) comes in two forms. Consider summing an array:

```c
sum = 0;
for (i = 0; i < n; i++)
    sum += a[i];
return sum;
```

- Data: accessing `a[0]`, `a[1]`, ... in turn (a stride-1 access pattern) exhibits spatial locality; accessing `sum` in every iteration exhibits temporal locality.
- Instructions: fetching the instructions of the loop body sequentially is spatial locality; executing the same loop repeatedly is temporal locality.

The larger the stride, the worse the spatial locality. For a three-dimensional array `int a[M][N][N]` traversed by a triple loop over `i, j, k`, writing `sum += a[k][i][j]` makes the innermost loop skip $N^2$ elements each time, so two consecutive accesses are almost never close together; writing `a[i][j][k]` instead accesses the elements in storage order (**row-major order**, [4.1.7](/4.1.7)).

The cache exploits the two kinds of locality as follows:

- Temporal locality: recently accessed contents are loaded into the cache, so the next access fetches them directly from the cache.
- Spatial locality: on a load, not only the requested word but the whole block around it is brought in.

**Definition 12.1.1 (Cache)** A small memory placed between the processor and main memory, implemented in SRAM, managed automatically by hardware, and holding copies of part of main memory to raise the average memory access speed is called a **cache**.

It has two characteristics: it is fast, with an access speed that roughly matches the processor; and it is transparent, since loading, lookup, and replacement are all done by hardware and the programmer does not (and usually cannot) manage it explicitly. The word "cache" also refers more generally to any level of the memory hierarchy that keeps copies for the level below:

| Cache | What it caches | Located in | Latency (cycles) | Managed by |
|---|---|---|---|---|
| Registers | 4- or 8-byte words | inside the core | 0 | compiler |
| **TLB** | **address translations** | on chip | 0–1 | hardware |
| L1 cache | 64 B blocks | in the core | 4–5 | hardware |
| L2 / L3 cache | 64 B blocks | in the core / shared on chip | 10–70 | hardware |
| **Virtual memory** | 4 KiB pages | main memory | hundreds | hardware and the **operating system** |
| Page cache (file cache) | parts of files | main memory | hundreds | operating system |
| Browser cache | web pages | local SSD | on the order of $10^5$ | browser |

This chapter and the next consider only the cache between the processor and main memory.

### 12.1.2. Blocks, Hits, and Misses

**Definition 12.1.2 (Cache Block)** The smallest unit of data exchanged between a cache and the next level of memory is called a **cache block**, usually 64 B. The place in the cache that holds one block, together with its tag and status bits, is called a cache line; by convention a block is also called a line.

Main memory is divided into blocks of the same size: the address divided by the block size gives the block number (block address), and the remainder is the offset within the block.

**Definition 12.1.3 (Hit and Miss)** When the data the processor wants to access is found in the cache, the access is a **hit**; when it is not found and the block containing it must be fetched from the next level of memory, the access is a **miss**. The fraction of accesses that hit is called the **hit rate** $h$, and the **miss rate** is $1 - h$. The time needed to access the cache on a hit (including deciding whether it is a hit) is called the **hit time**; the extra time needed on a miss to fetch the block from the next level, load it into the cache, and deliver the data to the processor is called the **miss penalty**.

The miss penalty is far larger than the hit time: a hit takes a few cycles, whereas the miss penalty includes the access time of the next level and the transfer time of the whole block, and can reach hundreds of cycles for main memory. The overall measure of a cache is:

**Definition 12.1.4 (Average Memory Access Time)** The average time required per memory access is called the **average memory access time** (AMAT):

$$
\mathrm{AMAT} = t_{\mathrm{hit}} + m \times t_{\mathrm{penalty}},
$$
where $t_{\mathrm{hit}}$ is the hit time, $m$ is the miss rate, and $t_{\mathrm{penalty}}$ is the miss penalty.

Another common form is $h\,t_{\mathrm{hit}} + (1 - h)\,T_{\mathrm{miss}}$, where $T_{\mathrm{miss}} = t_{\mathrm{hit}} + t_{\mathrm{penalty}}$ is the total time of one missing access (look up the cache, discover the miss, then pay the miss penalty). The two forms are equal; if $T_{\mathrm{miss}}$ is mistaken for the miss penalty and substituted into the first form, the hit time is counted twice.

**Example 12.1.1** A cache has a hit time of 1 cycle, a miss rate of $5\%$, and a miss penalty of 100 cycles, so $\mathrm{AMAT} = 1 + 0.05 \times 100 = 6$ cycles. When the miss rate drops to $2\%$, AMAT $= 3$ cycles: a small change in the miss rate has a large effect on the average memory access time, because it is multiplied by a very large miss penalty.

### 12.1.3. Four Questions to Solve

Every level of the memory hierarchy must answer the following four questions. This chapter answers the first two, and [4.10.13](/4.10.13) the last two:

| Question | Meaning | Options |
|---|---|---|
| Where to place (mapping) | Which cache locations a block of main memory may occupy | direct mapped, set associative, fully associative |
| How to find (lookup) | How to decide whether the requested block is in the cache and in which line | select the set by index, compare tags, check the valid bit |
| Whom to replace (replacement) | On a miss with no free slot, which block to evict | random, FIFO, **LRU** and its approximations |
| How to write (write policy) | How writes keep the cache and main memory consistent | **write-through** or write-back; whether to allocate on a write miss |

In addition, the granularity of data exchange, that is, the block size, must be chosen: a large block exploits spatial locality better, but has a higher miss penalty and fewer blocks ([4.10.13](/4.10.13)).

### 12.1.4. Typical Parameter Values

The orders of magnitude of the parameters of each cache level in modern general-purpose processors are as follows (models differ greatly; take them only as a reference):

| Parameter | L1 (per core, instructions and data separate) | L2 (per core) | L3 (shared by cores) |
|---|---|---|---|
| Capacity | 32–64 KiB | 0.5–3 MiB | several MiB to over a hundred MiB |
| Block size | 64 B | 64 B | 64 B |
| Associativity | 8–12 ways | 8–16 ways | 12–16 ways or more |
| Hit time | 4–5 cycles | 12–17 cycles | 40–70 cycles |
| Hit rate | usually above 90% | program dependent | program dependent |

A miss that goes all the way to DRAM main memory takes 80–100 ns, which is about 400 cycles on a 4–5 GHz processor.

## 12.2. Direct Mapping

### 12.2.1. Mapping Rule and Address Partitioning

**Definition 12.2.1 (Direct Mapping)** Suppose the cache has $2^s$ lines. If block $j$ of main memory can be placed only in line $j \bmod 2^s$ of the cache, the mapping is called **direct mapping**.

Since the number of lines is a power of 2, $j \bmod 2^s$ is just the low $s$ bits of the block number. For an $n$-bit address and a block size of $2^b$ bytes, the memory address is divided into three fields:

| Tag | Index | Block offset |
|---|---|---|
| high $t = n - s - b$ bits | middle $s$ bits | low $b$ bits |

The index selects the only line of the cache that may hold the block; the block offset selects the byte within the block; $2^t$ blocks map to the same line, so the cache must record which of them it currently holds.

**Definition 12.2.2 (Tag and Valid Bit)** The high-order address bits stored with each cache line to identify which block of main memory the line currently holds are called the **tag**; the single bit that indicates whether the contents of the line are valid is called the **valid bit**.

At power-on, at reset, or after a **context switch** (in some designs) the valid bits of all lines are cleared; once a line is loaded with data, its valid bit is set to 1. An access is a hit only if the valid bit is 1 and the tag in the line equals the tag field of the address. The block offset and the index need not be stored in the tag: the offset is within the block, and the index is the line number itself.

The lookup procedure of a direct-mapped cache (left in the figure below) is:

1. The index selects a line through a **decoder**, and the valid bit, tag, and data block of that line are read out.
2. A comparator compares the tag read out with the tag field of the address, and the result is ANDed with the valid bit to give the hit signal.
3. The block offset controls a **multiplexer** that selects the requested word from the block.

![Lookup hardware of a direct-mapped (left) and a two-way set-associative (right) cache. The index (set number) selects a line or a set; the tag comparator also checks the valid bit; in the set-associative cache all ways are compared in parallel, and the way that hits controls the data multiplexer](./plots/cache-lookup.py)

**Example 12.2.1** Main memory is 4 GiB (32-bit addresses), the cache is 4 KiB, the block size is 4 B, and the cache is direct mapped. The block offset is $b = 2$ bits, the number of lines is $4096 / 4 = 1024 = 2^{10}$, the index is $s = 10$ bits, and the tag is $t = 32 - 10 - 2 = 20$ bits.

If the block size is changed to 16 B and the cache capacity to 64 KiB, then $b = 4$ (2 bits select one of the 4 words in the block, 2 bits select a byte within a word), the number of lines is $64\,\mathrm{Ki} / 16 = 4096$, $s = 12$, and $t = 16$. Each line reads out 128 bits of data, and a 4-to-1 multiplexer selects 32 bits according to the word number within the block.

### 12.2.2. A Step-by-Step Access Example

**Example 12.2.2** The cache has 8 lines, a block size of 16 B, and is direct mapped. Block number $= \lfloor \text{address} / 16 \rfloor$, index $=$ block number $\bmod 8$, and tag $= \lfloor \text{block number} / 8 \rfloor$. The cache is initially empty, and the following addresses are read in order:

| Address | Block | Index | Tag | Result | Remark |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | miss | first access to block 0 |
| 16 | 1 | 1 | 0 | miss | first access to block 1 |
| 32 | 2 | 2 | 0 | miss | first access to block 2 |
| 4 | 0 | 0 | 0 | hit | same block as address 0 (spatial locality) |
| 8 | 0 | 0 | 0 | hit | |
| 36 | 2 | 2 | 0 | hit | |
| 32 | 2 | 2 | 0 | hit | repeated access (temporal locality) |
| 128 | 8 | 0 | 1 | miss | first access to block 8, evicts block 0 from line 0 |
| 148 | 9 | 1 | 1 | miss | first access to block 9, evicts block 1 |
| 0 | 0 | 0 | 0 | miss | block 0 was evicted by block 8 |
| 128 | 8 | 0 | 1 | miss | block 8 is evicted by block 0 again |
| 4 | 0 | 0 | 0 | miss | |
| 132 | 8 | 0 | 1 | miss | |

Of the first 9 accesses, 4 hit, a hit rate of $4/9 \approx 44\%$, and the 5 misses are all caused by the first access to a block. The last 4 accesses all miss: blocks 0 and 8 map to the same line and evict each other when accessed alternately, even though 5 lines of the cache are empty. This "thrashing" is the main drawback of direct mapping; [4.10.13](/4.10.13) calls these two kinds of misses **compulsory misses** and **conflict misses**. Section 12.4 redoes this example with a two-way set-associative cache.

:::

### 12.2.3. Total Number of Bits in a Cache

Besides data, a cache must store tags and valid bits (and, for a write-back cache, a **dirty bit**, [4.10.13](/4.10.13)); the capacity usually quoted counts only the data part.

**Example 12.2.3** 32-bit addresses, 64 KiB of data, a block size of 16 B, direct mapped. By Example 12.2.1 there are 4096 lines and the tag is 16 bits. Each line has $128$ bits of data, a 16-bit tag, and a 1-bit valid bit, 145 bits in all, so the total number of bits is

$$
4096 \times 145 = 593\,920\ \text{bits} = 72.5\ \mathrm{KiB},
$$
about $13\%$ more than the data part alone. The larger the block, the smaller the share taken by tags and valid bits.

### 12.2.4. Characteristics of Direct Mapping

- Each block of main memory can be placed in only one fixed line of the cache, so the hardware is simplest: only one comparator is needed, and the tag has $t = n - s - b$ bits (if main memory has $2^m$ blocks and the cache has $2^s$ lines, the tag has $m - s$ bits); the hit time is short, and on a miss there is no choice of whom to replace.
- Cache utilization is low: when several frequently accessed blocks map to the same line, they evict one another even if other lines are idle. For example, the sequence of blocks 0, 8, 0, 8, ... misses every time in a cache of 8 lines.

## 12.3. Fully Associative Mapping

**Definition 12.3.1 (Fully Associative Mapping)** If any block of main memory can be placed in any line of the cache, the mapping is called **fully associative mapping**.

The address is divided into only two fields, the tag and the block offset, and the tag is the complete block number. A lookup must compare the tag of the address with the tags of all lines simultaneously, so every line needs a comparator; a memory that is searched by content rather than by address in this way is called a **content-addressable memory** (CAM), also known as an associative memory.

**Example 12.3.1** Main memory is 4 GiB, the cache is 4 KiB, the block size is 4 B, and the cache is fully associative. The block offset is 2 bits and the tag is $32 - 2 = 30$ bits; the cache has 1024 lines and needs 1024 30-bit comparators and one 1024-to-1 data multiplexer. If main memory has $2^m$ blocks and the cache has $n$ lines, the tag is $m$ bits and there are $n$ comparators.

Fully associative mapping is the most flexible: a block can go in any free position, and there are no conflict misses. The price is many comparison circuits, long tags, and high power consumption, and the hit time is hard to keep short. It is therefore used only where the number of lines is small, such as the **TLB** (a few dozen entries) and the victim cache.

## 12.4. Set-Associative Mapping

### 12.4.1. Organization

**Definition 12.4.1 (Set-Associative Mapping)** Divide the lines of the cache into $S = 2^s$ sets of $E$ lines each; block $j$ of main memory can be placed only in set $j \bmod S$, but in any line of that set. This mapping is called **$E$-way set-associative mapping**, or simply **set-associative mapping**, and $E$ is called the associativity (number of ways).

Set-associative mapping is a compromise between the previous two: it is direct mapped across sets and fully associative within a set. The address is divided into the tag, the set index, and the block offset, as in direct mapping, except that the index selects a set. On a lookup, the $E$ lines of the set are read in parallel and their tags are compared simultaneously by $E$ comparators; the hit signals of the ways are ORed to give the overall hit signal, and they also control the $E$-to-1 data multiplexer (right of the figure above).

In general, a cache is described by the parameters $(S, E, B)$: $S = 2^s$ sets, $E$ lines per set, and $B = 2^b$ bytes per block, giving a data capacity of

$$
C = S \times E \times B.
$$
The address is divided into a $t = n - s - b$ bit tag, an $s$-bit set index, and a $b$-bit block offset. $E = 1$ is direct mapping; $S = 1$ (a single set) is fully associative mapping. For a fixed capacity, each doubling of the associativity halves the number of sets, so the index loses one bit and the tag gains one.

**Example 12.4.1** A four-way set-associative cache has 256 sets, a block size of 4 B, and 32-bit addresses: the block offset is 2 bits, the index 8 bits, the tag 22 bits, and the data capacity is $256 \times 4 \times 4\,\mathrm{B} = 4\ \mathrm{KiB}$. The hardware is four arrays of 256 lines, each storing the valid bit, a 22-bit tag, and 32 bits of data, with 4 comparators and one 4-to-1 multiplexer.

### 12.4.2. A Step-by-Step Access Example

**Example 12.4.2** Redo Example 12.2.2 with a two-way set-associative cache: still 8 lines with a block size of 16 B, now divided into 4 sets, set number $=$ block number $\bmod 4$, and the least recently used line in the set is replaced (LRU).

| Address | Block | Set | Result | Contents of the set after the access |
|---|---|---|---|---|
| 0 | 0 | 0 | miss | block 0 |
| 16 | 1 | 1 | miss | block 1 |
| 32 | 2 | 2 | miss | block 2 |
| 4 | 0 | 0 | hit | block 0 |
| 8 | 0 | 0 | hit | block 0 |
| 36 | 2 | 2 | hit | block 2 |
| 32 | 2 | 2 | hit | block 2 |
| 128 | 8 | 0 | miss | blocks 0, 8 |
| 148 | 9 | 1 | miss | blocks 1, 9 |
| 0 | 0 | 0 | hit | blocks 0, 8 |
| 128 | 8 | 0 | hit | blocks 0, 8 |
| 4 | 0 | 0 | hit | blocks 0, 8 |
| 132 | 8 | 0 | hit | blocks 0, 8 |

Of 13 accesses, 8 hit, whereas the direct-mapped cache had only 4 hits: blocks 0 and 8 can now stay in set 0 at the same time. For this access sequence, a fully associative cache (8 lines) gives the same result as the two-way set-associative cache, because only 5 blocks are involved and no set ever fills up.

:::

### 12.4.3. Comparison of the Three Mapping Schemes

| | Direct mapped | $E$-way set associative | Fully associative |
|---|---|---|---|
| Positions a memory block may occupy | exactly 1 line | $E$ lines in one set | any line |
| Address partitioning | tag, index, offset | tag, set index, offset | tag, offset |
| Number of comparators | 1 | $E$ | number of lines |
| On a miss | replace directly, no choice | choose a line to replace within the set | choose among all lines |
| Hit time | shortest | slightly longer (a way must be selected after comparison) | longest |
| Conflict misses | most | decrease as $E$ grows | none |
| Typical use | early caches, some large last-level caches | caches at all levels in modern processors (4–16 ways) | TLBs, small buffers |

All three can be viewed as special cases of set-associative mapping. As a rule of thumb, a direct-mapped cache of capacity $N$ has about the same miss rate as a two-way set-associative cache of capacity $N/2$; beyond an associativity of 8 the improvement in miss rate is small ([4.10.13](/4.10.13)).

**Example 12.4.3** 32-bit addresses, a data capacity of 64 KiB, a block size of 64 B, so $1024$ lines in all. The block offset is $b = 6$ bits. For different associativities:

| Associativity | Sets | Index bits | Tag bits | Total tag bits | Comparators |
|---|---|---|---|---|---|
| 1 (direct mapped) | 1024 | 10 | 16 | $16\,384$ | 1 |
| 2 | 512 | 9 | 17 | $17\,408$ | 2 |
| 4 | 256 | 8 | 18 | $18\,432$ | 4 |
| fully associative | 1 | 0 | 26 | $26\,624$ | 1024 |

Now a modern example: an L1 data cache of 32 KiB, 8 ways, and 64 B blocks has $32\,\mathrm{Ki} / (8 \times 64) = 64$ sets, a 6-bit index and a 6-bit offset, 12 bits in all, exactly the page offset of a 4 KiB page. This is no coincidence: [4.10.14](/4.10.14) explains that it allows address translation and cache lookup to proceed in parallel. An L1 of 48 KiB and 12 ways also has 64 sets.

:::

## 12.5. The Cache Read Path and Hardware

### 12.5.1. Read Hits and Read Misses

When the processor accesses the cache:

1. The index of the address selects a set, and the valid bit, tag, and data of every way are read out in parallel.
2. The tags are compared and the valid bits checked; on a hit, the block offset selects the data and delivers it to the processor, and the access completes within the hit time.
3. On a miss, the cache controller sends a read request to the next level of memory, reads back the whole block, writes it into the selected line (the replacement policy decides which one), fills in the tag, sets the valid bit to 1, and then completes the access again.

While a miss is being handled, the processor cannot continue executing instructions that depend on the data. A simple in-order **pipeline** stalls as a whole on a miss until the data returns (the stall mechanism of [4.10.9](/4.10.9)): on an instruction cache miss, instruction fetch is frozen, the **PC** of the instruction is sent to memory, and the instruction is fetched again once the block has been loaded; on a data cache miss, the MEM stage and all earlier stages are frozen. A miss is discovered during execution, and the hardware handles it in the same way as a hazard, rather than handing it to the operating system as with a **page fault**.

Two common ways to shorten the miss penalty are critical word first, which first fetches the word the processor needs from memory and then the rest of the block, and early restart, which delivers the needed word to the processor as soon as it arrives without waiting for the whole block to be loaded. An out-of-order processor can also keep executing unrelated instructions during a miss and handle several misses at once (a non-blocking cache, which records outstanding misses in a set of miss status registers).

### 12.5.2. Physical Organization of the Arrays

A real cache stores tags and data in two separate SRAM arrays: the tag array is narrower and can be read first to do the comparison; the data array is wider. To keep the hit time short, a set-associative L1 usually reads the tags and data of all ways in a set in parallel and selects the way after the hit; the larger L2 and L3, to save power, often compare the tags first and read only the data of the way that hits, spending one or two more cycles. So that an instruction fetch and a data read or write can occur in the same cycle, L1 is split into an instruction cache and a data cache (the idea of the **Harvard architecture** applied to the cache hierarchy, which eliminates the **structural hazard** of [4.10.9](/4.10.9)), whereas L2 and L3 hold instructions and data together.

### 12.5.3. How a Cache Attaches to the System

In a system connected by a bus, a cache can be attached in two ways:

| Scheme | Structure | Advantages | Disadvantages |
|---|---|---|---|
| Look-aside | The cache and main memory hang in parallel on the bus; every processor access goes to both at once, and on a hit the cache supplies the data first and cancels the memory access | simple and inexpensive; on a miss the memory access has already started | every access occupies the bus, so other **bus masters** can hardly use the bus concurrently |
| Look-through | The bus is split into two segments; the cache sits between the processor and main memory, and only misses access the rear segment of the bus | on a hit the rear bus is not used, so other masters can use it at the same time, giving high bus utilization | complex and expensive; on a miss the cache must be checked before main memory is accessed |

The caches of modern processors are integrated on the chip, and the caches at all levels and the memory controller are connected by on-chip interconnect, so the organization is in effect always look-through; the bus itself is covered in [4.10.16](/4.10.16).

## 12.6. Simulating a Cache in Python

The behavior of a cache can be simulated exactly with a few dozen lines of code. The simulator below implements an $(S, E, B)$ organization with LRU replacement: each set keeps its tags in order of recency in an `OrderedDict`; on a hit the tag is moved to the end, and on a miss with a full set the first (least recently used) tag is deleted.

```python
from collections import OrderedDict


class Cache:
    def __init__(self, size, block, ways):
        self.block, self.ways = block, ways
        self.nsets = size // (block * ways)
        self.sets = [OrderedDict() for _ in range(self.nsets)]
        self.hits = self.misses = 0

    def access(self, addr):
        blk = addr // self.block          # block number
        s = self.sets[blk % self.nsets]   # set index = low bits of the block number
        tag = blk // self.nsets           # tag = remaining high bits
        if tag in s:
            s.move_to_end(tag)            # mark as most recently used
            self.hits += 1
            return True
        self.misses += 1
        if len(s) >= self.ways:
            s.popitem(last=False)         # evict the least recently used block
        s[tag] = True
        return False


trace = [0, 16, 32, 4, 8, 36, 32, 128, 148, 0, 128, 4, 132]
for ways in (1, 2):
    c = Cache(size=128, block=16, ways=ways)
    print(ways, "".join("H" if c.access(a) else "M" for a in trace), c.hits)
```

```text
1 MMMHHHHMMMMMM 4
2 MMMHHHHMMHHHH 8
```

The output agrees with Example 12.2.2 and Example 12.4.2. We use it to compare two orders of traversing an $n \times n$ matrix of `double` (stored in row-major order): by rows (the inner loop runs over the column index $j$) and by columns (the inner loop runs over the row index $i$). The cache is 32 KiB, 8-way, with 64 B blocks.

![Simulated miss rate: row traversal is always 1/8; column traversal approaches 1 when n is a multiple of a high power of 2 (dots) and when n > 512](./plots/traversal-miss-rate.py)

The results can be explained by the address partitioning:

- In row traversal, each 64 B block holds 8 elements and each block misses only on its first access, so the miss rate is always $1/8$, independent of $n$.
- In column traversal, two consecutive accesses are $8n$ bytes apart and always fall in different blocks. A column uses $n$ blocks; if these blocks can stay in the cache at the same time, the next column (whose 8 adjacent elements share blocks) hits entirely, and the miss rate is still $1/8$. The cache has 512 lines in all, so for $n > 512$ the blocks of one column do not fit and the miss rate gradually approaches 1.
- Spikes also appear for $n \le 512$: the set number of the block holding the $i$-th element of a column is $\lfloor 8ni / 64 \rfloor \bmod 64$. For $n = 64k$ it is $8ki \bmod 64$, so only $64 / \gcd(8k, 64)$ sets are used; for $n = 256$, for example, only 2 sets, 16 lines in all, are used, and the 256 blocks of a column evict one another, so every access misses. This is a typical conflict miss, unrelated to capacity.

This explains two common rules of thumb in numerical computing: traverse arrays in storage order, and avoid making the row length of a matrix exactly a high power of 2 (if necessary, pad a few elements at the end of each row, for example by storing an array of $256$ columns as $257$ columns).

## Summary

| Topic | Key points |
|---|---|
| Principle | Exploit temporal locality (keep recently accessed blocks) and spatial locality (load whole blocks); managed by hardware, transparent to the programmer |
| Parameters | block (line), hit and miss, hit rate $h$, miss rate $1 - h$, hit time, miss penalty; Definition 12.1.4: $\mathrm{AMAT} = t_{\mathrm{hit}} + m\,t_{\mathrm{penalty}}$ |
| Four questions | where to place, how to find, whom to replace, how to write |
| Address partitioning | $t$-bit tag, $s$-bit index, $b$-bit block offset, $t = n - s - b$; a hit requires a valid bit and a matching tag |
| Direct mapped | block $j$ goes to line $j \bmod 2^s$; one comparator; many conflict misses |
| Fully associative | any line; one comparator per line (CAM); used for small structures such as the TLB |
| Set associative | $C = S \times E \times B$; direct mapped across sets, fully associative within a set; $E$ comparators plus an $E$-to-1 multiplexer; the mainstream for modern caches |
| Read path | hit: select set, compare, select word; miss: stall, fetch the whole block, fill the line, redo the access; critical word first and early restart |
| Simulation | row traversal miss rate $1/(\text{elements per block})$; column traversal is limited by capacity and set conflicts, worst when the row length is a high power of 2 |

## Questions

1. A cache has a data capacity of 16 KiB, a block size of 32 B, and 32-bit addresses. Find the number of tag, index, and block offset bits for direct-mapped, 4-way set-associative, and fully associative organizations.

   **Answer** The block offset is $b = 5$ bits, and there are $16\,\mathrm{Ki}/32 = 512$ lines. Direct mapped: 9 index bits and $32 - 9 - 5 = 18$ tag bits. 4-way set associative: $128$ sets, 7 index bits, and 20 tag bits. Fully associative: no index, and 27 tag bits.
2. For the cache of Example 12.2.2 (8 lines, 16 B blocks, direct mapped), how many hits does the address sequence $0, 64, 128, 0, 64, 128$ produce? What about a two-way set-associative cache with LRU?

   **Answer** The block numbers are 0, 4, 8, 0, 4, 8. Direct mapped: the indexes are 0, 4, 0, 0, 4, 0. The first three accesses all miss (block 8 evicts block 0); the 4th (block 0) misses and evicts block 8; the 5th (block 4) hits; the 6th (block 8) misses. There is 1 hit in all. Two-way set associative (4 sets): all three blocks map to set 0, which has only 2 lines. Under LRU: 0 misses, 4 misses, 8 misses (evicts 0), 0 misses (evicts 4), 4 misses (evicts 8), 8 misses (evicts 0), so there are 0 hits. When three blocks are accessed in turn in a set of two lines, LRU evicts exactly the block that will be used next; in this case the direct-mapped cache does somewhat better.
3. Why does a cache take the low bits of the block number rather than the high bits as the index?

   **Answer** Adjacent blocks (spatial locality) differ in their low bits and share their high bits. With the low bits as the index, a contiguous range of addresses is spread over different sets and can stay in the cache together; with the high bits, a large contiguous range of addresses maps to the same set and the blocks conflict with one another.
4. A 4-way set-associative cache has 128 sets, a block size of 64 B, and 40-bit addresses; each line has a 1-bit valid bit and a 1-bit dirty bit. Find the data capacity and the total number of bits.

   **Answer** The data capacity is $128 \times 4 \times 64\,\mathrm{B} = 32\ \mathrm{KiB}$. The offset is 6 bits, the index 7 bits, and the tag $40 - 13 = 27$ bits. Each line has $512 + 27 + 2 = 541$ bits, so the total is $512 \times 541 = 276\,992$ bits $= 33.8\ \mathrm{KiB}$.
5. Using the simulator of §12.6, consider traversing an $n = 256$ matrix by columns: if the cache is changed to fully associative (512 lines, LRU), what is the miss rate? What type of miss does this show the misses at $n = 256$ to be?

   **Answer** With a fully associative cache, the 256 blocks of a column all fit in the 512 lines, and in the next column the 8 adjacent elements share a block, so the miss rate returns to $1/8$. With 8 ways the miss rate is 1, and the extra misses are caused entirely by the mapping restriction: they are conflict misses, not a shortage of capacity.
