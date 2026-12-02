---
title: Virtual Memory
description: "The motivation for virtual memory (independent address spaces, sharing, protection) and its analogy with the cache; paged virtual memory: page tables, page table entries, the page table base register, and page table size; the hardware flow of address translation and the division of labor between hardware and software on a page fault; TLB organization, virtually indexed physically tagged caches, and the choice of page size; RISC-V satp, Sv32 addresses and page table entries, the page table walk algorithm, megapages and Sv39/Sv48/Sv57, sfence.vma; segmentation and paged segmentation, x86 segment descriptors; end-to-end address translation on x86-64."
source_hash: 309ff40c20ce
---

The caches of [4.10.12](/4.10.12) and [4.10.13](/4.10.13) make **main memory** "look" as fast as SRAM; **virtual memory** applies the same idea between main memory and secondary storage, making secondary storage "look" like main memory that can be accessed directly, while giving each program an independent, protected address space. [4.11.4](/4.11.4) discussed **virtual memory** from the point of view of the **operating system**: the abstraction of the address space, **paging** and **multi-level page tables**, the **translation lookaside buffer**, the handling of **page faults**, and page replacement. This chapter discusses the same mechanism from the hardware side: how the processor performs address translation on every instruction fetch and memory access, who sets and checks each bit of a page table entry, what the hardware does on a page fault, and how address translation works together with the cache without slowing down memory accesses. The concrete examples are RISC-V Sv32/Sv39 paging and the four-level page table of x86-64.

## 14.1. Motivation for Virtual Memory

### 14.1.1. Two Problems

Without virtual memory, the address the processor issues is a **physical address** of main memory. This raises two problems:

1. Can a program run when it (more precisely, the data it uses over a period of time, its **working set**) is larger than physical memory? The early approach was for the programmer to split the program by hand into several segments (overlays) and manage loading and unloading personally.
2. When several programs run at the same time, how does the programmer know, while writing the program, where in main memory its code and data will be placed? What if several programs need to share code (for example, a **shared library**)? How can one program be prevented from reading or writing the memory of another program or of the operating system?

The idea of the solution is to make the address space a programmer uses independent of the main memory the program actually occupies. The program uses **virtual addresses**, which the **memory management unit** (MMU) in the processor converts to physical addresses on every memory access (**address translation**). This yields:

| Function | How it is realized |
|---|---|
| Larger capacity | Main memory holds only the pages of the address space in use; the rest stay in secondary storage and are brought in when accessed (**demand paging**) |
| Independent **address space** | Each **process** has its own page table, and the same virtual address maps to different **page frames** in different processes |
| Sharing | Virtual pages of different processes map to the same page frame (shared libraries, shared memory, **copy-on-write**) |
| Protection | A page table entry records the read, write, execute, and **user mode** access permissions; the hardware checks them on every access and raises an **exception** to the operating system on a violation |
| Flexible allocation | Any page of a program can be loaded into any page frame of main memory; contiguous physical memory is not needed |

### 14.1.2. Analogy with the Cache

Virtual memory and the cache are the same mechanism at two adjacent layers of the **memory hierarchy**, with different terminology:

| | Cache | Virtual memory |
|---|---|---|
| Level | cache–main memory | main memory–secondary storage (SSD, disk) |
| Main purpose | bridge the speed gap between main memory and the processor | provide a large, independent address space and enable sharing and protection |
| Unit of exchange | block (64 B) | page (4 KiB and up) |
| Not found | cache miss | page fault |
| **Miss penalty** | about 100 ns (hundreds of cycles) | about 0.1 ms for an SSD, about 10 ms for a hard disk ($10^5$–$10^7$ cycles) |
| Placement | **direct mapping** or **set-associative mapping** | **fully associative mapping**: any virtual page can go in any page frame |
| Lookup | hardware compares tags | look up the page table (accelerated by the TLB) |
| Replacement | simple policies implemented in hardware | **page replacement policies** implemented by the operating system |
| Write policy | write-back or **write-through** | write-back only (**dirty bit**) |
| Implemented by | hardware | hardware performs translation and checks; the operating system handles page faults |

All these differences stem from miss penalties that differ by several orders of magnitude: a page fault is extremely expensive, so pages must be large (one transfer amortizes the access time of secondary storage), placement must be fully associative (to lower the page fault rate), replacement is worth implementing in software with a sophisticated algorithm (a few microseconds of computation are negligible relative to millisecond I/O), and writes can only be write-back (writes to secondary storage are too slow); nor does the processor wait idly during a page fault, since the operating system switches to another process.

## 14.2. Paged Virtual Memory

### 14.2.1. Virtual and Physical Addresses

In **paging**, the virtual address space and physical memory are both divided into equal-sized **pages** and **page frames**, and the page size is a power of 2, $P = 2^p$. An address is divided into two fields:

$$
\text{virtual address} = \text{virtual page number (VPN)} \,\|\, \text{page offset}, \qquad \text{physical address} = \text{physical page number (PPN)} \,\|\, \text{page offset}.
$$
The page offset (the low $p$ bits) is unchanged; only the page number needs translating. The translation is based on the **page table**: an array indexed by the VPN, in which each **page table entry** (PTE) gives the PPN of the page and the control bits:

| Field | Meaning | Set by |
|---|---|---|
| **Valid bit** (present bit) | whether the page is mapped and in main memory; when 0, the other bits are free for software use, for example to record the location of the page in secondary storage | operating system |
| PPN | page frame number, concatenated with the page offset to form the physical address | operating system |
| **Permission bits** | readable, writable, executable; whether user mode access is allowed | operating system; checked by hardware on every access |
| Accessed bit (reference bit) | whether the page has been accessed since it was last cleared, for page replacement to consult | set to 1 by hardware, cleared by the operating system |
| Dirty bit (**modified bit**) | whether the page has been written since it was last cleared; on eviction only dirty pages need to be written back to secondary storage | set to 1 by hardware, cleared by the operating system |
| Others | global mapping, cacheability, etc. | operating system |

**Definition 14.2.1 (Page Table Base Register)** The processor register that holds the physical address of the current process's page table (the root page table for a multi-level page table) is called the **page table base register**.

The page table itself is in main memory and is accessed by physical address. The page table base register is part of the process state, and the operating system rewrites it on a **context switch**, thereby switching to another process's address space. The page table base register of RISC-V is `satp` (§14.5.1), and that of x86 is `CR3`.

### 14.2.2. Page Table Size

**Example 14.2.1** With 32-bit virtual addresses, 4 KiB pages, and 4 B page table entries: the VPN has 20 bits, a linear page table has $2^{20}$ entries and occupies 4 MiB, one per process. With 48-bit virtual addresses and 8 B entries, a linear page table has $2^{36}$ entries and occupies 512 GiB, which cannot be implemented at all.

:::

In practice, most of a process's address space is empty, and what is brought into main memory cannot exceed physical memory. There are two ways to reduce the space taken by page tables:

- **Multi-level page tables**: the VPN is divided into several fields that index level by level, and next-level page tables are allocated only for the address regions actually used (§14.5). For example, in Sv32, a process whose code and data occupy the bottom 8 MiB of the address space and whose stack occupies the top 1 MiB needs only the root page table and 3 second-level page tables (each second-level table maps 4 MiB), 16 KiB in all instead of 4 MiB.
- **Inverted page tables**: one entry per physical page frame, looked up by VPN through a hash table, so the table size is proportional to physical memory and independent of the virtual address space (used by PowerPC and IA-64, rare today).

## 14.3. The Hardware Flow of Address Translation

Every instruction fetch, load, and store must translate its address first. The translation proceeds as follows:

```mermaid
flowchart TD
    A[Processor issues a virtual address] --> B{TLB hit?}
    B -- yes --> C{Permission check passes?}
    B -- no --> D[Page table walk: read PTEs level by level from the page table base]
    D --> E{Valid leaf PTE found?}
    E -- yes --> F[Load the translation into the TLB]
    F --> C
    E -- no --> G[Page fault exception: record the faulting address and cause]
    C -- yes --> H[Form the physical address, access cache and main memory]
    C -- no --> G
    G --> I[Operating system: bring in the page and update the page table, or terminate the process]
    I --> J[Return and re-execute the instruction]
    J --> A
```

On a page fault, the division of labor between hardware and software is as follows:

- Hardware: when it finds during translation that the PTE is invalid or the permissions do not match, it does not complete the access but raises a **page fault** exception, which must be precise ([4.10.10](/4.10.10)): all instructions before this one have completed, and neither it nor any later instruction has changed the processor state. In RISC-V, the hardware stores the PC of the instruction in `sepc` (or `mepc`), the faulting virtual address in `stval`, and the cause in `scause`: instruction page fault 12, load page fault 13, store page fault (including **atomic operations**) 15; it then jumps to the handler. x86 puts the faulting address in `CR2`.
- Software: the operating system's page fault handler decides whether the address is legal; if so, it finds a free page frame (evicting a page by the **page replacement policy** if necessary, writing a dirty page back first), starts I/O to read the page in, updates the PTE, and returns ([4.11.4](/4.11.4)); if not, it signals the process.
- On return, the instruction that faulted is re-executed, not the next one: `sepc` holds the address of this very instruction, and the handler does not add 4 to it as it does for `ecall`. A faulting instruction must therefore be safe to re-execute, which is why **precise exceptions** are required.

In a five-stage **pipeline**, an instruction page fault is detected in the IF stage and load and store page faults in the MEM stage, and in each case the later instructions must be flushed when the exception reaches the commit point. I/O takes tens of microseconds to several milliseconds, during which the operating system switches to other processes.

## 14.4. The TLB

### 14.4.1. TLB Organization

Without improvement, every memory access would first read a PTE (several reads for a multi-level page table) and then the data, multiplying the number of memory accesses. Page table accesses also exhibit **locality**, so the processor uses a dedicated cache to hold recently used translations: the **translation lookaside buffer** (TLB). From a hardware point of view, the TLB is simply a cache whose address is the VPN and whose data are the PPN and control bits:

- Each entry holds the VPN as the tag (its high bits for a set-associative TLB), the PPN, a valid bit, permission bits, a dirty bit (and accessed bit), an **address space identifier** (ASID), a global bit, and the page size.
- It is small and must be fast: an L1 TLB usually has 32–96 entries, fully associative or 4–8-way set associative, and completes its lookup in the same cycle as the L1 cache; an L2 TLB has one or two thousand to several thousand entries, is 8–12-way set associative, and takes a few to a dozen or so cycles.
- The page table walk itself often has a dedicated cache too (a page walk cache), which holds the PTEs of the upper levels so that a TLB miss need not start reading from the root page table.

There are two ways to handle a TLB miss:

| Method | Process | Examples |
|---|---|---|
| Hardware walk | a **page table walker** in the processor (a finite-state machine) reads the page table and fills the TLB, transparent to software; a page fault occurs only when no valid mapping is found | x86, Arm, most RISC-V implementations |
| Software fill | the TLB miss itself is an exception: the pipeline stops, and the operating system's handler reads the page table, writes the entry into the TLB with a **privileged instruction**, then returns and re-executes | MIPS, early SPARC; the RISC-V specification also allows implementing it with an M-mode handler |

Software fill lets the operating system choose the page table format freely, but every TLB miss pays the cost of an exception, which becomes a bottleneck in high-performance systems, so hardware walking is now the mainstream.

When processes are switched, the old process's translations in the TLB are no longer valid. If TLB entries carry no ASID, the whole TLB must be flushed; with ASIDs, the entries of different processes can coexist, and only entries whose ASID matches the current process (or whose global bit is 1) can hit. After the operating system modifies a page table, it must also invalidate the old translations in the TLB (RISC-V uses `sfence.vma`, §14.5.5; on a multicore the other cores must be notified too, which is called a **TLB shootdown**).

### 14.4.2. TLB and Cache Working Together

A cache can be indexed and tagged with virtual or physical addresses, and the three organizations each have pros and cons:

| Scheme | Process | Problem |
|---|---|---|
| Physically indexed, physically tagged (PIPT) | look up the TLB first to get the physical address, then access the cache | translation and cache access are serial, so the **hit time** is long; L2 and L3 both use this |
| Virtually indexed, virtually tagged (VIVT) | access the cache directly with the virtual address, translating only on a miss | one physical address may have two virtual addresses (aliases), producing two copies in the cache; the same virtual address means different data in different processes, so the cache must be flushed on a process switch or carry an ASID; permission checks still need the TLB |
| Virtually indexed, physically tagged (VIPT) | index the cache with the page offset part of the virtual address while looking up the TLB; compare physical tags | requires both the index and the block offset to lie within the page offset |

**Definition 14.4.1 (Virtually Indexed, Physically Tagged)** A cache organization in which the low bits of the virtual address that need no translation (the page offset part) select the cache set in parallel with the TLB lookup, and the physical page number supplied by the TLB is then compared with the physical tags of the lines in that set, is called **virtually indexed, physically tagged** (VIPT).

Since the page offset is the same in the virtual and physical address, as long as the number of bits of the set index plus block offset does not exceed the number of bits of the page offset, a VIPT cache behaves exactly like a PIPT cache and has no alias problem, while its hit time is as short as that of a VIVT cache. The condition can be written as

$$
\frac{\text{cache capacity}}{\text{associativity}} \le \text{page size}.
$$
With 4 KiB pages and 64 B blocks there are at most 64 sets: an 8-way L1 is at most 32 KiB and a 12-way one at most 48 KiB. This is why the L1 data caches of modern x86 processors stay at 32–48 KiB and gain capacity by increasing associativity; Apple M-series processors, which use 16 KiB pages, can build a 128 KiB, 8-way L1. A larger L1 needs extra hardware to detect and eliminate aliases.

### 14.4.3. Choosing the Page Size

| Large pages | Small pages |
|---|---|
| smaller page table, larger range covered by the TLB | less **internal fragmentation** (on average half a page wasted per region) |
| one transfer from secondary storage carries more data, amortizing the access time | less unneeded data brought in |
| a VIPT L1 can be larger | finer granularity of page sharing and copy-on-write |

The product of the number of TLB entries and the page size is called the *TLB reach*. A 64-entry L1 TLB with 4 KiB pages covers only 256 KiB, far less than the working sets of present-day programs; with 2 MiB **huge pages** it covers 128 MiB. As main memory grows and the performance gap between secondary storage and main memory widens, pages tend to grow: the base page of x86-64 is still 4 KiB, with additional 2 MiB and 1 GiB huge pages (Linux's huge pages and **transparent huge page** mechanism); Arm64 supports three base page sizes of 4, 16, and 64 KiB, Apple's systems use 16 KiB, and newer Android versions have begun to support 16 KiB pages.

Page replacement is done by the operating system ([4.11.4](/4.11.4)); the hardware support is the accessed bit and the dirty bit: the accessed bit is used to approximate LRU (for example, the **clock algorithm**), and clean pages that need no write-back are evicted preferentially.

## 14.5. Paging in RISC-V

The RISC-V privileged architecture provides page-based virtual memory in S-mode (supervisor mode) and U-mode (**user mode**); M-mode always accesses physical addresses (for **privilege levels** see [4.10.10](/4.10.10)). A paging scheme is written Sv$X$, where $X$ is the number of bits of the virtual address: RV32 uses Sv32, and RV64 uses Sv39, Sv48, or Sv57. The base page size is 4 KiB.

### 14.5.1. satp

`satp` (supervisor address translation and protection) is the S-mode **control and status register** that controls paging:

| | MODE | ASID | PPN |
|---|---|---|---|
| RV32 (32-bit `satp`) | bit 31, 1 bit: 0 is Bare (no translation), 1 is Sv32 | bits 30–22, 9 bits | bits 21–0, 22 bits |
| RV64 (64-bit `satp`) | bits 63–60, 4 bits: 0 is Bare, 8 is Sv39, 9 is Sv48, 10 is Sv57 | bits 59–44, 16 bits | bits 43–0, 44 bits |

The PPN is the physical page number of the root page table, so the physical address of the root page table is $\mathrm{satp.PPN} \times 4096$. The ASID is an optional address space identifier; an implementation may support only some of its bits (even 0 bits), and it is used to reduce TLB flushes on context switches. At boot, the M-mode program writes `satp` to 0, disabling paging, before first entering S-mode; the S-mode operating system writes `satp` to enable paging after it has built the page tables.

### 14.5.2. Sv32 Addresses and Page Table Entries

Sv32 translates a 32-bit virtual address to a 34-bit physical address (able to address 16 GiB of physical memory) using a two-level page table:

| Format | Fields (from high to low bits) |
|---|---|
| Virtual address (32 bits) | VPN[1]: bits 31–22 (10 bits) \| VPN[0]: bits 21–12 (10 bits) \| page offset: bits 11–0 (12 bits) |
| Physical address (34 bits) | PPN[1]: bits 33–22 (12 bits) \| PPN[0]: bits 21–12 (10 bits) \| page offset: bits 11–0 (12 bits) |
| Page table entry (32 bits) | PPN[1]: bits 31–20 (12 bits) \| PPN[0]: bits 19–10 (10 bits) \| RSW: bits 9–8 \| D \| A \| G \| U \| X \| W \| R \| V (bits 7–0) |

Each page table has $2^{10}$ entries of 4 B, exactly one page, and must be page-aligned. The meaning of the PTE bits:

- V: valid bit. When 0, all other bits are don't-cares and software may use them freely.
- R, W, X: readable, writable, executable. When all three are 0, the PTE is a pointer to the next-level page table (non-leaf); otherwise it is a leaf PTE. A writable page must also be readable, so the combination $W = 1, R = 0$ is reserved:

  | X W R | Meaning |
  |---|---|
  | 000 | pointer to the next-level page table |
  | 001 | read-only page |
  | 011 | read-write page |
  | 100 | execute-only page |
  | 101 | read-execute page |
  | 111 | read-write-execute page |
  | 010, 110 | reserved |
- U: when 1, U-mode may access the page. S-mode normally cannot access pages with U = 1 unless the SUM bit of `sstatus` is 1; regardless of SUM, S-mode can never execute code in a page with U = 1.
- G: global mapping, present in all address spaces (for example, mapping the **kernel** into every process); the TLB need not distinguish it by ASID, and it is not invalidated by flushes by ASID.
- A, D: accessed bit and dirty bit. A means the page has been read, written, or fetched from since it was last cleared, and D means it has been written. The specification allows two ways of managing them: a page fault is raised if A is 0 on an access (or D is 0 on a write) and software sets the bit (the Svade extension); or the hardware atomically updates the PTE to set them to 1. Hardware never clears them. Software that does not depend on these two bits should set them to 1 in advance in the PTE.
- RSW: reserved for operating system software and ignored by hardware.

A PTE at any level may be a leaf. A leaf PTE in the root page table maps a 4 MiB megapage, whose virtual and physical addresses must both be 4 MiB aligned, that is, PPN[0] of the leaf PTE must be 0, otherwise a page fault is raised.

![Two-level page table walk in Sv32: satp.PPN gives the root page table, VPN[1] selects the PTE pointing to the second-level page table, VPN[0] selects the leaf PTE, and its PPN is concatenated with the page offset to form the 34-bit physical address](./plots/sv32-walk.py)

### 14.5.3. The Page Table Walk

**Definition 14.5.1 (Page Table Walk)** The process by which, on a TLB miss, the hardware page table walker (or software) starts from the page table base and reads PTEs level by level according to the fields of the virtual page number until it obtains a leaf PTE or determines that translation fails is called a **page table walk**.

**Algorithm 14.5.1 (Sv32 Address Translation)** The input is a virtual address $\mathit{va}$; the output is a physical address $\mathit{pa}$ or an exception. Write $\mathrm{PAGESIZE} = 2^{12}$, $\mathrm{LEVELS} = 2$, $\mathrm{PTESIZE} = 4$.

1. Let $a = \mathrm{satp.PPN} \times \mathrm{PAGESIZE}$ and $i = \mathrm{LEVELS} - 1$.
2. Read the PTE $\mathit{pte}$ at address $a + \mathit{va}.\mathrm{VPN}[i] \times \mathrm{PTESIZE}$. If this read violates a **physical memory protection** (PMP) or physical memory attribute check, raise the access fault exception corresponding to the original access type.
3. If $\mathit{pte}.V = 0$, or $\mathit{pte}.R = 0$ and $\mathit{pte}.W = 1$, or reserved bits are set, raise a page fault exception.
4. If $\mathit{pte}.R = 1$ or $\mathit{pte}.X = 1$, this is a leaf PTE; go to step 5. Otherwise it points to the next-level page table: let $i = i - 1$; if $i < 0$, raise a page fault exception; otherwise let $a = \mathit{pte}.\mathrm{PPN} \times \mathrm{PAGESIZE}$ and go to step 2.
5. If $i > 0$ and $\mathit{pte}.\mathrm{PPN}[i-1 : 0] \ne 0$, this is a misaligned superpage; raise a page fault exception.
6. Check whether the access is permitted according to the current privilege level, the U bit, and the SUM and MXR bits of `mstatus`, and then check the access type against the R, W, and X bits (a fetch needs X, a load needs R, a store needs W); if it is not permitted, raise a page fault exception.
7. If $\mathit{pte}.A = 0$, or the access is a store and $\mathit{pte}.D = 0$: raise a page fault exception if the Svade extension is implemented; otherwise atomically check that the PTE has not changed and set A (and D on a store) to 1.
8. Translation succeeds: the page offset of $\mathit{pa}$ equals that of $\mathit{va}$; if $i > 0$ (a superpage), $\mathit{pa}.\mathrm{PPN}[i-1:0] = \mathit{va}.\mathrm{VPN}[i-1:0]$; and $\mathit{pa}.\mathrm{PPN}[\mathrm{LEVELS}-1 : i] = \mathit{pte}.\mathrm{PPN}[\mathrm{LEVELS}-1 : i]$.

The page fault exception raised corresponds to the type of the original access: instruction page fault, load page fault, or store page fault. The physical address obtained must also pass the physical memory protection check before it can be accessed ([4.10.10](/4.10.10)). Sv39 and the other schemes use the same algorithm, differing only in $\mathrm{LEVELS}$ and $\mathrm{PTESIZE}$.

**Example 14.5.1** Let `satp.PPN = 0x80000` (the root page table is at physical address `0x8000_0000`), and let a U-mode program load from virtual address `0x0040_3A2C`.

1. Decompose the virtual address: $\mathrm{VPN}[1] = \texttt{0x0040\_3A2C} \gg 22 = 1$, $\mathrm{VPN}[0] = (\texttt{0x0040\_3A2C} \gg 12) \mathbin{\&} \texttt{0x3FF} = 3$, and the page offset is `0xA2C`.
2. Read entry 1 of the root page table, at address $\texttt{0x8000\_0000} + 1 \times 4 = \texttt{0x8000\_0004}$. Suppose its value is `0x2000_0401`: the low 10 bits `0x001` mean V = 1 and R = W = X = 0, so it is a pointer; PPN $=$ `0x2000_0401` $\gg 10 =$ `0x80001`.
3. Read entry 3 of the second-level page table, at address $\texttt{0x8000\_1000} + 3 \times 4 = \texttt{0x8000\_100C}$. Suppose its value is `0x2004_8CD7`: the low 8 bits `0xD7` $= 1101\,0111_2$, that is, D = A = 1, G = 0, U = 1, X = 0, W = R = V = 1, a user-readable and writable data page; PPN $=$ `0x80123`.
4. Check: U-mode accesses a page with U = 1, and a load requires R = 1, both satisfied; A is already 1.
5. Physical address $= \texttt{0x80123} \times 4096 + \texttt{0xA2C} = \texttt{0x8012\_3A2C}$ (the top two bits of the 34-bit physical address are 0).

If entry 1 of the root page table is changed to the leaf PTE `0x2000_00CF` (PPN[1] $=$ `0x200`, PPN[0] $= 0$, flags `0xCF`: D, A, X, W, R, V are 1, U = 0), it maps a 4 MiB megapage that only S-mode can access: physical address $= \texttt{0x200} \times 2^{22} + (\texttt{0x0040\_3A2C} \mathbin{\&} \texttt{0x3F\_FFFF}) = \texttt{0x8000\_3A2C}$. A U-mode load then raises a load page fault because U = 0.

:::

The page table walk for one TLB miss reads main memory (or the cache) 2 times in Sv32, 3 times in Sv39, and 4 times in Sv48, which is why a TLB and page walk caches are needed.

### 14.5.4. Sv39, Sv48, and Sv57

The RV64 paging schemes keep the structure of Sv32: PTEs grow to 8 B, each page table has 512 entries (still 4 KiB), and the VPN at each level has 9 bits:

| Scheme | Virtual address | Levels | Physical address | Pages mapped by leaf PTEs at each level |
|---|---|---|---|---|
| Sv32 | 32 bits | 2 | 34 bits | 4 KiB, 4 MiB |
| Sv39 | 39 bits | 3 | 56 bits | 4 KiB, 2 MiB, 1 GiB |
| Sv48 | 48 bits | 4 | 56 bits | plus 512 GiB |
| Sv57 | 57 bits | 5 | 56 bits | plus 256 TiB |

In Sv39, bits 63–39 of the 64-bit virtual address must all equal bit 38 (sign extension), otherwise a page fault is raised; the usable addresses thus form two halves, a user region at the bottom and a kernel region at the top, which the operating system can distinguish by the top bit. The Sv39 PTE, from high to low, is: N (1 bit), PBMT (2 bits), reserved (7 bits), PPN[2] (26 bits), PPN[1] (9 bits), PPN[0] (9 bits), RSW (2 bits), D A G U X W R V. More levels give a larger virtual address space but also more memory for page tables and longer walk latency, so RV64 offers several schemes for the system to choose from, and Sv39 is enough for most systems.

Several extensions add functionality on top of this: Svnapot uses the N bit to mark a naturally aligned group of contiguous pages (for example, 16 4 KiB pages forming 64 KiB) as a whole so that the TLB covers them with one entry; Svpbmt uses the PBMT field to specify the memory type per page (cacheable main memory, non-cacheable, I/O); the H extension (virtualization) adds two-stage address translation: the guest's page table translates a guest virtual address to a guest physical address, and the **hypervisor**'s page table then translates that to a host physical address, which is **nested paging** ([4.11.9](/4.11.9)).

### 14.5.5. sfence.vma, SUM, and MXR

The translations in the TLB are copies of the page table, but the hardware does not guarantee that they are consistent with it: after the operating system modifies a page table, it must execute `sfence.vma` to tell the processor to invalidate the corresponding translations, and also to ensure that earlier writes to the page table are visible to later page table walks.

| rs1 | rs2 | Effect |
|---|---|---|
| `x0` | `x0` | invalidate all translations in all address spaces |
| `x0` | ASID | invalidate all non-global translations of that ASID |
| virtual address | `x0` | invalidate translations of that virtual address in all address spaces |
| virtual address | ASID | invalidate the non-global translation of that virtual address in that ASID |

`sfence.vma` affects only the **hardware thread** that executes it; the TLBs on other cores must be invalidated by the operating system through an inter-core **interrupt** that makes each of them execute it (a TLB shootdown).

Two bits in `mstatus` (and its S-mode view `sstatus`) affect permission checks: when SUM (permit supervisor user memory access) is 1, S-mode may read and write pages with U = 1, and the kernel turns it on only while copying user data in a **system call**, keeping it off otherwise to prevent the kernel from misusing user pointers; when MXR (make executable readable) is 1, loads from pages with X = 1 are also permitted, which is used to read instructions in execute-only pages.

### 14.5.6. Implementing Paging in a Pipeline

When implementing Sv32 on a five-stage pipelined RISC-V processor for teaching ([4.10.19](/4.10.19)), the main points are:

- Address translation goes in the memory-access state machines of the IF and MEM stages: instruction fetches, loads, and stores first read PTEs and check permissions according to Algorithm 14.5.1, and then access the bus with the physical address. Without a TLB each access needs two extra memory reads, and a small fully associative TLB can be added first to improve performance.
- Page faults must be precise. If exceptions are handled in the EX stage, the page table must be consulted early in EX to probe for page faults about to occur in MEM, which may need an extra **bus master**; if exceptions are handled in the MEM stage, the jumps and CSR writes of the EX stage must be prevented from taking effect until MEM confirms there is no exception.
- A system with only 32-bit physical addresses can simply drop the top two bits of the 34-bit physical address.
- When running a simple monitor program, the functions of the RSW, D, A, and G bits need not be implemented: software sets A and D to 1 in advance, and the hardware simply raises a page fault if it finds A = 0 or needs D.

## 14.6. Segmentation and Paged Segmentation

### 14.6.1. Segmentation

**Segmentation** divides the address space into variable-length segments according to the logical structure of the program (code, data, stack, individual modules). A logical address consists of a segment number and an offset within the segment, and the hardware translates it using a segment table:

1. The segment table base register plus the segment number locates the segment table entry, which holds the segment start address, segment length, a loaded bit, and protection and sharing flags.
2. When the loaded bit is 0, a segment-missing exception is raised; when the offset within the segment is not less than the segment length, an out-of-bounds exception is raised; when the access type violates the protection flags, a protection exception is raised.
3. Physical address $=$ segment start address $+$ offset within the segment.

Segment boundaries correspond to the natural boundaries of the program, which makes compilation, linking, and sharing and protection by module convenient (for example, a read-only code segment); but segment lengths vary, allocating contiguous space in main memory is difficult and causes **external fragmentation**, and a segment that is too large cannot be loaded as a whole.

### 14.6.2. Paged Segmentation

**Definition 14.6.1 (Paged Segmentation)** The memory management scheme in which a program is first divided into segments by logical unit, each segment is then divided into fixed-size pages, and address translation goes first through the segment table and then through that segment's page table is called **paged segmentation**.

It combines the advantages of the two: allocation and swapping of main memory are done in units of pages, with no external fragmentation, and sharing and protection can be done per segment. The disadvantage is that address translation needs one more table lookup.

### 14.6.3. Segmentation and Paging on x86

In the protected mode of 32-bit x86, the logical address a program issues consists of a 16-bit segment selector and a 32-bit offset within the segment:

- Selector: the high 13 bits are an index into a descriptor table, the 1-bit TI selects the global descriptor table GDT (0) or the local descriptor table LDT (1), and the low 2 bits are the requested privilege level RPL. Each of the two tables has at most $2^{13}$ descriptors, so a program can use at most $2^{14}$ segments of at most 4 GiB each.
- Segment descriptor (8 B): a 32-bit segment base (stored in three pieces, bits 31–24, 23–16, and 15–0, a format inherited for 80286 compatibility), a 20-bit segment limit (in units of 4 KiB when the G bit is 1), the type, the privilege level DPL, the present bit P, and so on.
- Linear address $=$ segment base $+$ offset; when paging is enabled, the linear address is further translated to a physical address by the page tables, otherwise the linear address is the physical address.

Each time a segment register is loaded, the processor reads the descriptor into the software-invisible part of the segment register (the descriptor cache), and later accesses use it directly without consulting the segment table each time. Segmentation cannot be turned off in protected mode; "no segmentation" means the flat model: all segments have base 0 and limit 4 GiB, so the linear address equals the offset. Modern operating systems all use the flat model and rely on paging alone. The 64-bit mode of x86-64 goes further and fixes the base of CS, DS, ES, and SS to 0 with no limit checking, keeping only the bases of FS and GS for **thread**-local storage, so segmentation has effectively been abolished.

## 14.7. A Real Example: End-to-End Address Translation on x86-64

The four-level paging structure of x86-64 was introduced in [4.11.4](/4.11.4): a 48-bit virtual address is divided into four 9-bit indexes and a 12-bit page offset, `CR3` points to the first-level page table, each level has 512 entries of 8 B, and one entry at the first to fourth levels corresponds to a region of 512 GiB, 1 GiB, 2 MiB, and 4 KiB respectively. Here we add the details that matter to the hardware.

The PTE format (taking a fourth-level entry that maps a 4 KiB page as the example):

| Bit | Name | Meaning |
|---|---|---|
| 0 | P | present bit; when 0 the other bits are used by the operating system (for example, to record the location of the page on disk) |
| 1 | R/W | 0 read-only, 1 read-write |
| 2 | U/S | 1 allows user-mode access |
| 3 | PWT | the page uses write-through (0 is write-back) |
| 4 | PCD | disable caching of this page (used for memory-mapped I/O) |
| 5 | A | accessed bit, set to 1 by the MMU on reads and writes and cleared by software |
| 6 | D | dirty bit, set to 1 by the MMU on writes and cleared by software |
| 8 | G | global page, not flushed from the TLB when `CR3` is switched |
| 12–51 | physical page number | 40 bits, physical addresses up to 52 bits, pages aligned to 4 KiB |
| 63 | XD | execute disable |

The entries of the upper levels have the same format, with the physical page number pointing to the next-level page table; bit 7 of the second- and third-level entries is PS: when 1, the entry itself is a leaf, mapping a 1 GiB or 2 MiB huge page respectively. PCD and PWT let the operating system control the cache write policy and cacheability per page, which are exactly the write-through and write-back of [4.10.13](/4.10.13). When `CR4.PCIDE` is 1, the low 12 bits of `CR3` hold the process-context identifier PCID (that is, the ASID), so switching processes need not flush the TLB. Since Ice Lake, Intel processors also support five-level paging (LA57): 57-bit virtual addresses, able to address 128 PiB.

**Example 14.7.1** Take the Core i7 (Nehalem) as an example and see how the TLB, page tables, and L1 cache work together on a load. The virtual address has 48 bits: a 36-bit VPN and a 12-bit page offset (VPO); the physical address has 52 bits: a 40-bit PPN and a 12-bit page offset (PPO).

- The L1 data TLB has 64 entries, 4-way set associative, that is, 16 sets: the low 4 bits of the VPN are the TLB set index (TLBI), and the high 32 bits are the TLB tag (TLBT).
- The L1 data cache is 32 KiB, 8-way, with 64 B blocks, that is, 64 sets: the low 6 bits of the physical address are the block offset (CO), the next 6 bits are the set index (CI), and the high 40 bits are the cache tag (CT).

CI and CO together are 12 bits, all from the page offset, which is the same in the virtual and the physical address. A load therefore proceeds as follows:

1. The processor sends the VPN to the TLB and the VPO to L1 at the same time: L1 uses CI to select a set and reads the tags and data of the 8 ways, while the TLB uses TLBI to select a set and compares TLBT.
2. On a TLB hit it supplies the 40-bit PPN, which is the CT, and this is compared with the tags of the 8 ways of that L1 set; on a hit the data is selected (this is VIPT).
3. On a TLB miss, the hardware starts from `CR3` and reads the 4 levels of PTEs in turn (these reads also go through the cache), loads the TLB, and then completes step 2; if P = 0 or the permissions do not match at some level, a page fault exception is raised.
4. On an L1 miss, the physical address is used to access L2, L3, and main memory in turn.

:::

## Summary

| Topic | Key points |
|---|---|
| Motivation | larger capacity, independent address space, sharing, protection, flexible allocation; the same mechanism as the cache, with the large miss penalty dictating large pages, full associativity, software replacement, and write-back |
| Paging | virtual address $=$ VPN $\|$ offset, physical address $=$ PPN $\|$ offset; PTE: valid, PPN, permissions, accessed bit, dirty bit; the page table base register (Definition 14.2.1) changes with the **context switch** |
| Page table size | linear page table $2^{\text{VPN bits}} \times$ entry size; compress with multi-level or inverted page tables |
| Page fault | hardware: precise exception, record PC, faulting address, and cause; software: bring in the page, update the page table; re-execute the instruction on return |
| TLB | a cache of the page table; hardware walk or software fill; ASID and global bit; `sfence.vma` after modifying the page table |
| VIPT | Definition 14.4.1; condition: capacity / associativity $\le$ page size; with 4 KiB pages L1 is limited to 32–48 KiB |
| Page size | large pages reduce TLB misses and page tables, small pages reduce internal fragmentation; TLB reach $=$ entries $\times$ page size |
| RISC-V | `satp` (MODE, ASID, PPN); Sv32: 10+10+12 bits, 34-bit physical address, PTE bits V R W X U G A D; Algorithm 14.5.1; 4 MiB megapages; Sv39/48/57: 9 bits per level, 8 B entries; SUM, MXR |
| Segmentation and **paged segmentation** | segment table (base, length, loaded bit, protection); paged segmentation goes segment first, then page; x86 selectors and descriptors, with modern systems using the flat model |
| x86-64 | four-level (or five-level) page tables, the PS bit for 2 MiB/1 GiB huge pages, PCD/PWT control caching, XD disables execution, PCID |

## Questions

1. With 32-bit virtual addresses, 16 KiB pages, and 4 B page table entries, how large is a single-level page table? If a two-level page table is used instead, with each table exactly one page, how should the VPN be divided?

   **Answer** The page offset is 14 bits and the VPN 18 bits, so the single-level page table is $2^{18} \times 4\,\mathrm{B} = 1\ \mathrm{MiB}$. One page holds $16\,\mathrm{Ki}/4 = 4096 = 2^{12}$ entries, so the second level uses 12 bits and the first level the remaining 6 bits (the root table has only 64 entries, 256 B, less than a page).
2. With the page tables of Example 14.5.1, what happens when U-mode stores to virtual address `0x0040_3A2C`? What if the second-level PTE is changed to `0x2004_8C93`?

   **Answer** In the original entry W = 1 and D = 1, so the store is allowed and writes to physical address `0x8012_3A2C`. The low 8 bits of the new entry are `0x93` $= 1001\,0011_2$: D = 1, A = 0, U = 1, X = W = 0, R = V = 1, a read-only page, so the store raises a store page fault in step 6 because W = 0 (scause = 15), with `stval` equal to `0x0040_3A2C`.
3. A VIPT L1 cache is 64 KiB with 64 B blocks, and the page size is 4 KiB. How many ways does it need at least to avoid the alias problem? What problem arises if it has only 4 ways?

   **Answer** We need $64\,\mathrm{KiB} / E \le 4\,\mathrm{KiB}$, so $E \ge 16$. With only 4 ways there are 256 sets, and the set index plus block offset take 14 bits, of which bits 12 and 13 belong to the VPN, so the same physical block can be placed in 4 different sets by different virtual addresses, creating aliases: after one copy is written, the other is still stale. The hardware must detect this additionally (for example, by checking the other possible sets on a miss), or the operating system must guarantee that aliased virtual addresses have the same two bits (page coloring).
4. Why does the page fault handler return to the instruction that faulted, whereas the system call handler returns to the instruction after `ecall`?

   **Answer** On a page fault the instruction has not completed, and after the page is brought in it must be re-executed to complete its memory access; the very function of `ecall` is to enter the handler, so it has completed when handling ends, and re-executing it would **trap** again, so the return address is advanced by 4. This also shows why a page fault must be a precise exception: before re-execution, neither this instruction nor any later one may have changed the state.
5. In a certain Sv39 system the TLB **miss rate** is $1\%$ (per memory access), and the three reads of the page table walk on a TLB miss take 20 cycles each on average (most hit in the cache). By how many cycles does address translation increase each memory access on average? What effect does using 2 MiB huge pages have?

   **Answer** Each memory access increases by $0.01 \times 3 \times 20 = 0.6$ cycles on average. A 2 MiB huge page makes the walk only two levels (the leaf is at the second level), so each TLB miss reads one fewer PTE; more importantly, the TLB reach grows 512 times and the TLB miss rate usually falls sharply, so both effects reduce the translation overhead.
6. (Open-ended) As main memory keeps growing, the physical memory of many computers already exceeds what programs need; is virtual memory still necessary?

   **Answer** Key points: virtual memory does more than enlarge capacity. An independent address space means a program need not know its physical location at link time; protection isolates processes from one another and from the kernel, the foundation of operating system security; shared libraries, copy-on-write, **memory-mapped files**, on-demand allocation, and address space layout randomization all depend on page tables; a **virtual machine** is also isolated by two-stage address translation. The cost is the overhead of TLB misses and page table walks, which can be reduced with huge pages, larger TLBs, and page walk caches. Only in embedded systems that do not need multi-process isolation is physical memory protection alone (for example, the PMP of RISC-V) often used without paging.
