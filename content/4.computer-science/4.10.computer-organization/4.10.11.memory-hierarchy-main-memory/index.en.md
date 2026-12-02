---
title: The Memory Hierarchy and Main Memory
description: The role of memory and the processor-memory performance gap; classification of memories by medium, access method, and volatility, with a short history; the goals of a memory hierarchy, the principle of locality, inclusion and coherence between levels, and typical parameters of each level; the six-transistor SRAM cell, organization, read/write timing, and the SRAM controller; the one-transistor DRAM cell, destructive read, refresh, address multiplexing, and the row buffer; organization of channels, DIMMs, ranks, chips, and banks, address mapping, interleaving, connecting main memory to the CPU, and memory expansion; SDRAM and the DDR generations, DDR5, LPDDR, GDDR, and HBM; comparison of memory technologies.
source_hash: 0453dc1968d1
---

The **von Neumann architecture** keeps programs and data together in memory: every instruction the processor executes must be fetched from memory, and many instructions access memory once more. Over several decades processor speed has improved by orders of magnitude, and the capacity of **main memory** has grown just as much, but its access latency has improved only a few times over: today a single DRAM access takes hundreds of processor clock cycles. The memory system has therefore become one of the foremost determinants of computer performance. This chapter opens the unit on the memory system. We first describe the place of memory in a computer and its classification, then present the memory hierarchy, the idea that resolves the conflict among "fast, large, and cheap," together with the **locality** on which it rests. We then go from the bottom up through the two kinds of semiconductor memory: SRAM, used as **cache**, and DRAM, used as main memory, covering their cells, chip organization, read/write timing, the organization of a DRAM memory system, and the evolution of the DDR generations. The following chapters discuss the **cache** ([4.10.12](/4.10.12), [4.10.13](/4.10.13)), virtual memory ([4.10.14](/4.10.14)), and secondary storage ([4.10.15](/4.10.15)); the **bus** between memory and processor is the subject of [4.10.16](/4.10.16).

## 11.1. The Role of Memory and the Performance Gap

The stored program makes the computer a general-purpose machine: the same hardware does a different job when the program is changed. The source programs, assembly programs, machine-language programs, and data of all kinds kept in memory are, to the memory, just bit strings. The processor accesses memory at least once per instruction (the instruction fetch), and loads and stores access it once more, so the speed of memory directly limits the speed of the processor.

**Example 11.1.1 (The Effect of Memory on Performance)** A processor runs at 1 GHz (clock cycle 1 ns) and has **CPI** $= 1.1$ when memory can always supply data immediately; 50% of its instructions are arithmetic-logic instructions, 30% are memory accesses, and 20% are branches. If 10% of the memory-access instructions must wait 50 cycles for memory, then

$$
\mathrm{CPI} = 1.1 + 0.30 \times 0.10 \times 50 = 1.1 + 1.5 = 2.6 .
$$

Performance drops to $1.1/2.6 \approx 42\%$ of the original, and the processor spends $1.5/2.6 \approx 58\%$ of its time waiting for memory. For every additional 1% of instructions that wait 50 cycles, the CPI increases by $0.01 \times 50 = 0.5$. With today's main memory latency of about 300 cycles, the problem is even more severe.
:::

The speed difference between the processor and DRAM is called the memory wall. In 1980 the row access time of DRAM was about 250 ns and the processor clock cycle was on the order of 100 ns, so the two were comparable; by the 2010s the row access time of DRAM had fallen to about 40 ns, while the processor clock cycle had reached about 0.3 ns and each cycle issued several instructions. Between 1980 and 2005 processor performance grew by 25%–50% per year, whereas DRAM latency improved by only a few percent per year. The main means of bridging this gap is the subject of this unit: the memory hierarchy and the cache.

**Example 11.1.2 (Matrix Multiplication)** Compute $C = AB$, where $A, B, C$ are all $n \times n$ matrices of doubles stored in C's **row-major order**. The most direct triple loop is

```c
for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++)
        for (int k = 0; k < n; k++)
            C[i][j] += A[i][k] * B[k][j];
```

The innermost loop accesses `A[i][k]` along a row (consecutive addresses) but `B[k][j]` along a column: successive accesses are $8n$ bytes apart, and for large $n$ each one falls in a different memory block. Merely swapping the two inner loops, so that the order becomes `for i, for k, for j`, makes the innermost loop access both `B[k][j]` and `C[i][j]` consecutively along rows; the number of operations is exactly the same, yet the speed can be several times higher. Further splitting the matrices into small blocks that fit in the cache (blocking), combined with loop unrolling and instruction scheduling, can make the program about 20 times faster than the most direct version on the same machine, whereas vector instructions and multithreading each contribute only a few times. In other words, for programs like this, understanding the memory hierarchy matters more than understanding the arithmetic unit. Blocking and the performance of NumPy are discussed in [4.4.7](/4.4.7), and how the cache works in [4.10.12](/4.10.12).
:::

## 11.2. Classification of Memories

### 11.2.1. Storage Media and History

A physical medium that can serve as memory must meet three conditions: it has two stable states that represent 0 and 1; the two states are easy to distinguish; and it is easy to switch between them. The commonly used media are semiconductors (charge on a capacitor, a bistable circuit, charge in a **floating gate**), magnetic materials (direction of magnetization), and optical media (reflectivity).

Early computers used many kinds of memory that have since disappeared. The EDSAC at the University of Cambridge in 1949 (led by Maurice Wilkes, who received the 1967 Turing Award for it) used mercury delay lines: data circulated as acoustic pulses in a tube of mercury and could be accessed only sequentially. From the 1950s to the early 1970s, main memory was core memory: each bit was a small ferrite ring threaded on a grid of wires, storing 0 or 1 as its direction of magnetization and manufactured by threading by hand; it kept its information without power, but the read was destructive (reading set the core to 0 and required a write-back), and the term "core dump" comes from this era. In 1970 Intel introduced the 1103, a 1 Kb DRAM chip, and within a few years semiconductor memory replaced core memory.

### 11.2.2. Access Methods

**Definition 11.2.1 (Random-Access Memory)** A memory in which any storage cell can be accessed directly by its address, with an access time independent of the position of the cell, is called a **random-access memory**, or RAM for short.

By access method, memories fall into four classes:

| Access method | Characteristic | Example |
|---|---|---|
| random access (RAM) | access time independent of location | semiconductor memory |
| sequential access (SAM) | can be accessed only in order of storage position; access time depends on position | magnetic tape |
| direct access (DAM) | first positions directly to a region (a **track**), then accesses sequentially within it | magnetic disk |
| content access (CAM, **content-addressable memory**) | given part of the content (a key), returns the matching cells | **tag** comparison in a cache, the TLB, lookup tables in network routers |

In everyday usage "RAM" usually means specifically readable and writable semiconductor memory, as opposed to read-only memory; strictly speaking, read-only memory is also random-access.

### 11.2.3. Volatility and Read/Write Characteristics

**Definition 11.2.2 (Non-Volatile Memory)** A memory that retains its stored information after power is removed is called a **non-volatile memory**; one that loses its information on power-off is called a volatile memory.

SRAM and DRAM are volatile; **read-only memory**, flash memory, magnetic disks, tapes, and optical discs are non-volatile. Semiconductor read-only memory has developed into a family according to how it is written ([4.9.9](/4.9.9)): mask ROM is written at manufacture, PROM is written once by the user, EPROM can be rewritten after erasure with ultraviolet light, and EEPROM can be erased and written byte by byte with electrical signals.

**Definition 11.2.3 (Flash Memory)** An EEPROM that stores information as charge in a floating gate or a charge-trap layer and is electrically erased in whole blocks is called a **flash memory**.

Flash memory was invented in the 1980s by Fujio Masuoka of Toshiba; "flash" refers to erasing a whole block at once. NOR flash can be read randomly byte by byte and suits firmware that is executed in place; NAND flash is read and written by page and erased by block, with high density and low price, and is the medium of **solid-state drives** and phone storage ([4.10.15](/4.10.15), [4.11.8](/4.11.8#sec-8.3.1)). Flash memory endures only a limited number of writes and cannot be overwritten in place, so a **flash translation layer** does the address remapping and **wear leveling**.

There are also some emerging non-volatile memories: phase-change memory (PCM, to which Intel and Micron's 3D XPoint belongs; its Optane products were discontinued in 2022), magnetoresistive memory (MRAM), and resistive memory (ReRAM). Their speed lies between DRAM and flash, and they are currently used mainly in embedded and special applications.

By role in the computer, memory is further divided into cache, main memory, and auxiliary memory (secondary storage), which form the hierarchy of the next section.

## 11.3. The Memory Hierarchy

### 11.3.1. Design Goals and Structure

An ideal memory would be as fast as possible, essentially satisfying the processor's demand for data; as large as possible, satisfying the program's demand for storage; as cheap as possible per bit, within what the user can afford; and reliable. In reality these goals conflict: fast memory (SRAM) has large cells and is expensive, so its capacity cannot be large; large and cheap memory (disk, flash) is slow. No single technology satisfies all of them, and the solution is to combine several technologies.

**Definition 11.3.1 (Memory Hierarchy)** A structure in which several memories of different speed, capacity, and price per bit are organized into levels from fast to slow, with each faster and smaller level holding the currently most used part of the information in the next slower and larger level, so that the overall access speed approaches that of the fastest level and the overall capacity and cost per bit approach those of the slowest, is called a **memory hierarchy**. The level that the processor accesses directly by address and that holds the running program and data is called **main memory**, or simply memory.

The typical hierarchy, from top to bottom, is: registers (allocated by the compiler, [4.10.3](/4.10.3)), **multilevel caches** (SRAM, managed by hardware, [4.10.12](/4.10.12)), main memory (DRAM), solid-state drives and **hard disk drives** (managed by the operating system and **virtual memory**, [4.10.14](/4.10.14)), and tape and remote storage. Cache and main memory together are called internal memory, and solid-state and hard disks are called external memory. The figure shows typical parameters of each level around 2025:

![The memory hierarchy. Higher levels are faster, smaller, and more expensive per bit; the levels above the dashed line lose their information when power is off. Latencies and capacities are typical orders of magnitude around 2025.](./plots/memory-pyramid.py)

### 11.3.2. The Principle of Locality

A memory hierarchy works because program accesses are not uniformly distributed but exhibit **locality** ([4.3.8](/4.3.8)):

- temporal locality: instructions and data accessed recently are likely to be accessed again soon, such as loop bodies, loop variables, and local variables near the top of the stack;
- spatial locality: cells near an accessed cell are likely to be accessed soon, such as sequentially executed instructions (branch instructions usually make up only about a fifth of all instructions), arrays scanned in order, and the fields of a structure.

Exploiting locality, the memory system copies recently accessed information and its neighbors (a block) to the faster level above, so that most later accesses can be completed there. If the access time of the upper level is $t_1$, the fraction of accesses not found in it (misses) is $m$, and the extra time to fetch from the next level on a miss is $t_2$, then the average access time is

$$
\bar t = t_1 + m\, t_2 .
$$

For example, with $t_1 = 1\,\mathrm{ns}$, $t_2 = 60\,\mathrm{ns}$, and $m = 2\%$, we get $\bar t = 1 + 0.02 \times 60 = 2.2\,\mathrm{ns}$, close to the speed of the upper level, with the capacity of the lower level. That $m$ can be this small depends entirely on the locality of programs; accesses without locality (such as random accesses into a huge array larger than the cache) degrade the whole hierarchy to the speed of the slowest level. The performance analysis of caches is in [4.10.13](/4.10.13).

### 11.3.3. Relations Between Levels

Classical textbooks lay down two principles for the relations between levels:

1. Coherence: copies of the same information at different levels should hold the same value;
2. Inclusion: information in an inner level (closer to the processor) is also present in its outer level; that is, the inner level holds copies of part of the information in the adjacent outer level, but not conversely.

These two describe the ideal case that is easiest to reason about, and real systems relax both. Coherence need not hold at every instant: a write-back cache allows the copy in the inner level to be temporarily newer than the outer level, as long as it is written back before being replaced or read by another processor, and a **coherence protocol** ensures that several processor cores see consistent values ([4.10.13](/4.10.13)). Inclusion is not required either: the last-level cache of many processors is non-inclusive or exclusive; for example, the L3 of the AMD Zen series mainly holds blocks evicted from L2, so that the same block does not occupy capacity in both levels.

## 11.4. Static Memory

### 11.4.1. The Six-Transistor Cell

**Definition 11.4.1 (Static Random-Access Memory)** A random-access memory that stores each bit in a bistable circuit (two cross-coupled inverters) and retains it indefinitely as long as power is on, without refresh, is called a **static random-access memory**, or SRAM for short.

The most common SRAM cell consists of six MOS transistors: two cross-coupled CMOS inverters (four transistors) form the bistable circuit, and its two complementary output nodes $Q$ and $\bar Q$ are connected through one access transistor each (two transistors) to a pair of complementary bit lines, bit and $\overline{\mathrm{bit}}$; the gates of the access transistors are connected to the word line.

- Write: put the value to be written on the bit lines (to write 1, bit $= 1$ and $\overline{\mathrm{bit}} = 0$), then assert the word line; the bit lines drive harder than the inverters in the cell and force the bistable circuit to flip to the new state.
- Read: first precharge both bit lines to a high level, then assert the word line; the side of the cell that holds 0 pulls its bit line low through the access transistor, and the sense amplifier detects the small voltage difference between the two bit lines and reads out the stored value. The read does not disturb the contents of the cell.

SRAM needs no refresh and its reads are nondestructive, so the access time and the cycle time are almost equal and it is fast; the price is six transistors per bit (eight-transistor cells also exist for more stable reads), a large area, a capacity per unit area only a small fraction of that of DRAM, and a high cost per bit. Today all levels of cache are integrated on the processor chip and use SRAM; standalone SRAM chips are used mainly in embedded systems, network equipment, and FPGA development boards.

### 11.4.2. Chip Organization

The storage cells are arranged in a two-dimensional array: one part of the address selects a word line through the row **decoder**, and the other part selects the required bits among those of the selected row through the column selection circuit (a multiplexer). Thus an $N$-bit address needs two $N/2$-bit decoders instead of one $N$-bit decoder, and the array is nearly square, so neither the word lines nor the bit lines become too long.

Take as an example the asynchronous SRAM chip IS61WV102416 commonly used on FPGA boards. Its capacity is $1\,\mathrm{M} \times 16$ bits (2 MiB), and its external pins are:

| Pin | Function |
|---|---|
| A0–A19 | 20-bit address, selecting one of $2^{20}$ 16-bit words |
| I/O0–I/O15 | 16-bit bidirectional data lines, shared by reads and writes |
| CE# | chip enable, active low |
| OE# | output enable, active low |
| WE# | write enable, active low |
| LB# / UB# | lower byte (I/O0–I/O7) / upper byte (I/O8–I/O15) enable, active low |

Its modes of operation (H is high, L is low, × is don't care):

| Mode | WE# | CE# | OE# | LB# | UB# | I/O0–I/O7 | I/O8–I/O15 |
|---|---|---|---|---|---|---|---|
| not selected | × | H | × | × | × | high-Z | high-Z |
| output disabled | H | L | H | × | × | high-Z | high-Z |
| read | H | L | L | L / H / L | H / L / L | output / high-Z / output | high-Z / output / output |
| write | L | L | × | L / H / L | H / L / L | input / high-Z / input | high-Z / input / input |

Reads and writes each have three byte combinations (only the low byte, only the high byte, or the whole word). The data lines are bidirectional, so the processor (or FPGA) side must also drive them through **tri-state buffers**: it drives the data lines when writing and releases them to high impedance when reading, so that the SRAM drives them.

### 11.4.3. Read and Write Timing

An asynchronous SRAM has no clock, and the order of its signals is constrained by a set of timing parameters:

![Read and write cycles of an asynchronous SRAM (write controlled by WE#). Read: data is valid $t_{\mathrm{AA}}$ after the address stabilizes, and remains for $t_{\mathrm{OHA}}$ after the address changes; write: the data must be stable $t_{\mathrm{SD}}$ before the rising edge of WE# and held for $t_{\mathrm{HD}}$ after it.](./plots/sram-timing.py)

| Parameter | Meaning | Typical value for a 10 ns chip |
|---|---|---|
| $t_{\mathrm{RC}}$ | read cycle: minimum time the address is held between two reads | $\ge 10\,\mathrm{ns}$ |
| $t_{\mathrm{AA}}$ | address access time: from stable address to valid data | $\le 10\,\mathrm{ns}$ |
| $t_{\mathrm{OHA}}$ | hold time of the old data after the address changes | $\ge 2\,\mathrm{ns}$ |
| $t_{\mathrm{WC}}$ | write cycle | $\ge 10\,\mathrm{ns}$ |
| $t_{\mathrm{SA}}$ | address setup time: from stable address to the falling edge of WE# | $\ge 0$ |
| $t_{\mathrm{PWE}}$ | minimum width of the low pulse of WE# | about $8\,\mathrm{ns}$ |
| $t_{\mathrm{SD}}$ / $t_{\mathrm{HD}}$ | setup / hold time of the data relative to the rising edge of WE# | about $6\,\mathrm{ns}$ / $\ge 0$ |

The key to write timing is that the address must be valid and stable before WE# and may change only after WE# returns high; otherwise a change of address while WE# is active would write the data into another cell. For a read, as long as CE# and OE# are active and the address is stable, the data appears on the data lines after $t_{\mathrm{AA}}$.

### 11.4.4. The SRAM Controller

The processor issues read and write requests over the on-chip bus, and the SRAM controller converts them into pin signals that satisfy the timing above. The following example comes from the RISC-V lab system on an FPGA ([4.10.19](/4.10.19)).

**Example 11.4.1 (SRAM Controller)** The 32-bit memory BaseRAM on the lab board consists of two IS61WV102416 chips in parallel: they share the 20-bit address and control signals, one connects to the low 16 bits of the data and the other to the high 16 bits, forming a $1\,\mathrm{M} \times 32$-bit $= 4\,\mathrm{MiB}$ memory that can be viewed as an array `uint32_t sram[1048576]`. The processor supplies byte addresses and each array element occupies 4 bytes, so byte addresses 0, 4, 8 correspond to SRAM indices 0, 1, 2; therefore

- the SRAM address $=$ bits 21 down to 2 of the byte address (`sram_addr = adr[21:2]`);
- the 4 byte-enable signals $=$ the byte-select signals of the bus inverted (`sram_be_n = ~sel`): to write only the lowest byte, `sel = 0001` and `be_n = 1110`; `be_n[1:0]` connects to LB# and UB# of the low-16-bit chip, and `be_n[3:2]` to those of the high-16-bit chip.

The bus side uses the Wishbone protocol ([4.10.16](/4.10.16)): the **bus master** asserts CYC and STB to request, WE distinguishes reads from writes, and it supplies the address ADR, write data DAT, and byte select SEL; the **bus slave** asserts ACK for one cycle when done, and for a read the data is valid together with ACK. Assuming the controller's clock period is no shorter than $t_{\mathrm{AA}}$ and $t_{\mathrm{PWE}}$ of the SRAM, implement it as a **finite-state machine**:

```mermaid
stateDiagram-v2
  [*] --> IDLE
  IDLE --> READ: CYC & STB & !WE
  READ --> READ_2
  READ_2 --> DONE: latch the data read
  IDLE --> WRITE: CYC & STB & WE
  WRITE --> WRITE_2
  WRITE_2 --> WRITE_3
  WRITE_3 --> DONE
  DONE --> IDLE: ACK asserted for one cycle
```

- Read: in the two cycles READ and READ_2, CE# and OE# are low and the address is held; at the end of READ_2 the data is stable and is latched, and in DONE it is returned to the bus together with ACK.
- Write: in the three cycles WRITE, WRITE_2, and WRITE_3, the address, data, and byte enables are held, CE# is low and OE# is high, and WE# is 1, 0, 1 in turn: the first cycle lets the address stabilize first (satisfying $t_{\mathrm{SA}}$), the second cycle performs the write, and the third cycle keeps the address and data held after WE# returns high (satisfying $t_{\mathrm{HD}}$).

```systemverilog
module sram_controller (
  input  logic        clk, rst,
  // Wishbone slave interface
  input  logic        wb_cyc_i, wb_stb_i, wb_we_i,
  input  logic [31:0] wb_adr_i, wb_dat_i,
  input  logic [3:0]  wb_sel_i,
  output logic        wb_ack_o,
  output logic [31:0] wb_dat_o,
  // SRAM pins
  output logic [19:0] sram_addr,
  inout  wire  [31:0] sram_data,
  output logic        sram_ce_n, sram_oe_n, sram_we_n,
  output logic [3:0]  sram_be_n
);
  typedef enum logic [2:0] {IDLE, READ, READ_2, WRITE, WRITE_2, WRITE_3, DONE} state_t;
  state_t state;
  logic   data_t;                            // 1: release the data bus (high-Z), 0: drive it

  assign sram_data = data_t ? 32'bz : wb_dat_i;   // tri-state buffer
  assign sram_addr = wb_adr_i[21:2];              // byte address -> word index
  assign sram_be_n = ~wb_sel_i;
  assign wb_ack_o  = (state == DONE);

  always_ff @(posedge clk)
    if (rst) state <= IDLE;
    else unique case (state)
      IDLE:    if (wb_cyc_i && wb_stb_i) state <= wb_we_i ? WRITE : READ;
      READ:    state <= READ_2;
      READ_2:  begin wb_dat_o <= sram_data; state <= DONE; end
      WRITE:   state <= WRITE_2;
      WRITE_2: state <= WRITE_3;
      WRITE_3: state <= DONE;
      DONE:    state <= IDLE;
      default: state <= IDLE;
    endcase

  always_comb begin
    sram_ce_n = 1'b1; sram_oe_n = 1'b1; sram_we_n = 1'b1; data_t = 1'b1;
    unique case (state)
      READ, READ_2:   begin sram_ce_n = 1'b0; sram_oe_n = 1'b0; end
      WRITE, WRITE_3: begin sram_ce_n = 1'b0; data_t = 1'b0; end
      WRITE_2:        begin sram_ce_n = 1'b0; data_t = 1'b0; sram_we_n = 1'b0; end
      default: ;
    endcase
  end
endmodule
```

A read takes 4 cycles (accepting the request in IDLE, READ, READ_2, DONE), and a write takes 5 cycles. This is conservative for a slow clock; for a faster clock, one only needs to increase the number of intermediate states according to the ratio of $t_{\mathrm{AA}}$ and $t_{\mathrm{PWE}}$ to the clock period. Note that `sram_data` is an `inout` port and must be described in tri-state form (`32'bz`) so that the synthesis tool generates a tri-state buffer on the FPGA I/O pin.
:::

## 11.5. Dynamic Memory

### 11.5.1. The One-Transistor Cell and Its Reads and Writes

**Definition 11.5.1 (Dynamic Random-Access Memory)** A random-access memory that stores one bit in a cell made of one MOS transistor and one capacitor, represents 1 and 0 by the presence or absence of charge on the capacitor, and must be refreshed periodically because the charge leaks away, is called a **dynamic random-access memory**, or DRAM for short.

In a DRAM cell (1T1C), one terminal of the capacitor is connected to the access transistor, whose gate is connected to the word line and whose other terminal is connected to the bit line. When the word line is high, the access transistor conducts and the capacitor is connected to the bit line; when it is low, the access transistor is off, the capacitor is isolated from the outside, and the information is held by the charge.

- Write: drive the bit line high (to write 1) or low (to write 0) and assert the word line; the capacitor charges or discharges to the level of the bit line.
- Read: first precharge the bit line to $V_{\mathrm{DD}}/2$, then assert the word line, and the capacitor shares charge with the bit line. The capacitance of the bit line is an order of magnitude larger than that of the cell, so the bit line voltage deviates from $V_{\mathrm{DD}}/2$ by only a few tens of millivolts: slightly up when 1 is stored, slightly down when 0 is stored. The sense amplifier detects this small change and amplifies the bit line to a full high or low level.

Because the charge has already been shared with the bit line during the read, the information in the cell is destroyed, which is called a destructive read. After the sense amplifier drives the bit line to full swing, the level is written back into the capacitor through the still-conducting access transistor, so the information is regenerated (restored); until this and the subsequent re-precharge of the bit line finish, the next access to the same array cannot begin, and this time (the precharge delay) is one reason why the cycle time of DRAM is noticeably longer than its access time.

A DRAM bit needs only one transistor and one capacitor (in modern processes the capacitor is built as a deep trench or a tall pillar), so the area is far smaller than for SRAM, giving high integration, large capacity, and low cost per bit; but charging and discharging the capacitor and sensing both take time, and together with refresh this makes DRAM slower than SRAM. The standby power of DRAM is mainly that of refresh, whereas for SRAM it is the leakage current of the transistors; per bit, DRAM uses less power.

### 11.5.2. Refresh

The charge on the capacitor leaks slowly through the access transistor and the substrate, and after a few tens of milliseconds 0 and 1 can no longer be reliably told apart.

**Definition 11.5.2 (Refresh)** The operation of periodically reading the cells and writing back their original values before the information is lost, in order to replenish the charge that has leaked from the DRAM capacitors, is called **refresh**. Refresh is carried out row by row: selecting a row regenerates all the cells of that row at once through the sense amplifiers.

DRAM specifies a retention time (the refresh period), within which all rows must be refreshed once. There are three ways to schedule the refresh of the rows in time:

| Scheme | Method | Advantage | Disadvantage |
|---|---|---|---|
| burst refresh | within a refresh period, set aside one stretch of time, stop reads and writes, and refresh all rows one after another | reads and writes are unaffected outside the stretch | the memory cannot be accessed during refresh ("dead time") |
| distributed refresh | refresh one row right after each read or write, taking the rows in turn | no dead time | the cycle of every access gets longer; refresh is too frequent |
| asynchronous refresh | divide the refresh period evenly into as many intervals as there are rows and refresh one row in each | dead time is spread out and short, and the access cycle is unchanged | needs a timing circuit |

**Example 11.5.1** The array of a DRAM chip has 128 rows $\times$ 128 columns, the cycle time is 0.5 μs, and a full refresh is required every 2 ms. Burst refresh needs $128 \times 0.5 = 64\,\mu\mathrm{s}$ during which no access is possible, which is $64/2000 = 3.2\%$ of the time; distributed refresh makes the cycle time 1 μs and refreshes all rows every 128 μs, far more often than the required 2 ms; asynchronous refresh refreshes one row every $2\,\mathrm{ms}/128 \approx 15.6\,\mu\mathrm{s}$, occupying only 0.5 μs each time.

Today's DDR memory uses the idea of asynchronous refresh but has the memory controller issue refresh commands: DDR4 requires all rows to be refreshed every 64 ms, and the controller issues one REF command on average every $t_{\mathrm{REFI}} = 64\,\mathrm{ms}/8192 = 7.8\,\mu\mathrm{s}$; the chip refreshes several rows within $t_{\mathrm{RFC}}$ (350 ns for an 8 Gb chip), during which the chip cannot be accessed, so the refresh overhead is about $350/7800 \approx 4.5\%$. DDR5 shortens the refresh period to 32 ms, with $t_{\mathrm{REFI}} = 3.9\,\mu\mathrm{s}$ and $t_{\mathrm{RFC}} = 295\,\mathrm{ns}$ for a 16 Gb chip, an overhead of about 7.6%; for this reason DDR5 adds a command that refreshes only one bank, so that the other banks remain accessible during refresh. The larger the chip capacity and the higher the temperature (leakage is faster, and above 85 °C the refresh rate doubles), the higher the cost of refresh.
:::

As cells keep shrinking, neighboring cells begin to disturb one another: repeatedly activating one row makes the charge of adjacent rows leak faster, causing bit flips before the refresh. This phenomenon is called RowHammer (systematically reported in 2014 by researchers at Carnegie Mellon University and Intel) and can be used to attack systems. DRAM and controllers have therefore added extra refreshes for frequently activated rows (such as the RFM command of DDR5 and counters inside the DRAM).

### 11.5.3. Address Multiplexing and Read/Write Timing

DRAM has high integration and large capacity, so its addresses have many bits. To save pins, the address is sent in two parts, a row address and a column address, over the same pins: the row address is sent first and latched at the falling edge of the row address strobe RAS# (row address strobe); then the column address is sent and latched at the falling edge of the column address strobe CAS#. For example, a $256\,\mathrm{K} \times 8$-bit asynchronous DRAM chip needs only 9 address lines ($2^{18} = 2^9 \times 2^9$), whereas an SRAM of the same capacity needs 18.

A read proceeds as follows: RAS# falls and selects a row, and all the cells of that row are read into the sense amplifiers; CAS# falls and selects a column, and after a delay the data appears on the data lines; after RAS# returns high, the array must precharge for $t_{\mathrm{RP}}$ before the next row access can begin. A write proceeds the same way, except that WE# is asserted before (or after) CAS# becomes active to write the data on the data lines into the selected column. Typical timing parameters of early asynchronous DRAM:

| Parameter | Meaning | 50 ns grade | 60 ns grade |
|---|---|---|---|
| $t_{\mathrm{RAC}}$ | row access time: from the fall of RAS# to valid data | 50 ns | 60 ns |
| $t_{\mathrm{RCD}}$ | minimum time from the fall of RAS# to the fall of CAS# | 11 ns | 14 ns |
| $t_{\mathrm{CAC}}$ | from the fall of CAS# to valid data | 13 ns | 15 ns |
| $t_{\mathrm{RAS}}$ | minimum width of the low pulse of RAS# | 50 ns | 60 ns |
| $t_{\mathrm{RP}}$ | precharge time: minimum width of the high level of RAS# | 30 ns | 40 ns |
| $t_{\mathrm{RC}}$ | cycle of a random read or write: minimum interval between two row accesses | 84 ns | 104 ns |
| $t_{\mathrm{PC}}$ | cycle of two column accesses in page mode | 20 ns | 25 ns |

The data is valid only when both conditions hold: $t_{\mathrm{RAC}}$ after the fall of RAS# and $t_{\mathrm{CAC}}$ after the fall of CAS#. The "60 ns DRAM" refers to $t_{\mathrm{RAC}}$, while at least $t_{\mathrm{RC}} = t_{\mathrm{RAS}} + t_{\mathrm{RP}} = 104\,\mathrm{ns}$ must separate two random accesses: the cycle time is much longer than the access time, which is another difference between DRAM and SRAM.

### 11.5.4. The Row Buffer and Open Pages

A row access reads the entire row (several thousand bits) into the sense amplifiers, while a column access takes only a few of those bits. If the next access is to another column of the same row, there is no need to activate the row again.

**Definition 11.5.3 (Row Buffer)** The set of sense amplifiers in a DRAM bank that holds the data of the currently activated row is called the **row buffer**. The row in the row buffer can be accessed repeatedly with only column addresses until it is closed by a precharge.

Early fast page mode DRAM exploited this: RAS# is held low, several column addresses are supplied in succession, and each takes only $t_{\mathrm{PC}}$ (see the figure below); EDO DRAM further let the data stay valid after CAS# returns high, shortening the page-mode cycle even more.

![A read of an asynchronous DRAM in fast page mode: after one row activation (RAS#), two column accesses (CAS#) are made. The first access has latency $t_{\mathrm{RAC}}$, and later accesses to the same row take only $t_{\mathrm{PC}}$; after the row is closed, a precharge of $t_{\mathrm{RP}}$ is required.](./plots/dram-timing.py)

By the state of the row buffer, an access falls into one of three cases whose costs differ greatly:

| Case | State of the row buffer | Operations needed | Approximate latency in DDR5 |
|---|---|---|---|
| row hit | the open row is the required one | column access only | $t_{\mathrm{CL}} \approx 15\,\mathrm{ns}$ |
| row empty | no row is open | activate + column access | $t_{\mathrm{RCD}} + t_{\mathrm{CL}} \approx 30\,\mathrm{ns}$ |
| row conflict | a different row is open | precharge + activate + column access | $t_{\mathrm{RP}} + t_{\mathrm{RCD}} + t_{\mathrm{CL}} \approx 45\,\mathrm{ns}$ |

The memory controller chooses a policy accordingly: the open-page policy keeps the row open after an access, betting that the next access will hit, which suits accesses with good locality; the closed-page policy precharges right after an access, turning every access into a "row empty," which suits server workloads with many random accesses. The controller also reorders requests, serving row hits first (FR-FCFS scheduling), which greatly affects the effective **bandwidth** of DRAM.

## 11.6. Organization of the DRAM Memory System

### 11.6.1. Channels, DIMMs, Ranks, Chips, and Banks

Seen from the processor downward, a DRAM memory system is a multilevel structure:

| Level | Meaning |
|---|---|
| channel | a set of independent address, command, and data lines coming out of the memory controller; a processor has 2 to 12 channels, which can work in parallel |
| DIMM | a memory module plugged into a channel; a channel can hold 1 or 2 |
| rank | a group of chips on a DIMM that share the chip select and respond together to one access, jointly providing the full data width of the channel (64 bits, 72 with ECC) |
| chip | one DRAM chip, providing 4, 8, or 16 bits of data (x4, x8, x16) |
| bank | a memory array inside a chip that can be activated and precharged independently |
| row, column | the two-dimensional array within a bank |

**Definition 11.6.1 (Bank)** A memory array inside a DRAM chip that has its own row decoder, storage array, and row buffer and can be activated, read, written, and precharged independently is called a **bank**.

The point of multiple banks is parallelism: while one bank is precharging or activating, the controller can access an already open row in another bank, hiding the latency of the row access. A DDR4 chip has 16 banks divided into 4 bank groups; a DDR5 chip has 32, divided into 8 groups. The interval between consecutive accesses within one group is longer than between different groups, so the controller tends to alternate between groups.

**Definition 11.6.2 (Dual In-Line Memory Module)** A memory module that carries several DRAM chips on a small circuit board, with the contacts on its two sides connected to different signals, and that is plugged as a whole into a motherboard slot, is called a **dual in-line memory module**, or DIMM for short.

Servers use RDIMMs with registers (addresses and commands are buffered by a register on the DIMM, allowing more chips to be attached), desktops use unbuffered UDIMMs, and laptops use the smaller SO-DIMMs; phones and thin laptops solder LPDDR chips directly on the board or package them together with the processor.

**Example 11.6.1** Let an x8 DRAM chip have 8 banks, each with 16K rows, and each row 2 KB (that is, 2K columns of 1 byte). Eight chips form one rank, and one DIMM has one rank on each side.

- Chip capacity: $8 \times 16\,\mathrm{K} \times 2\,\mathrm{KB} = 256\,\mathrm{MiB} = 2\,\mathrm{Gb}$;
- Rank capacity: $8 \times 256\,\mathrm{MiB} = 2\,\mathrm{GiB}$; one column access gives 1 byte from each of the 8 chips, 8 bytes in total; the DIMM capacity is 4 GiB;
- The physical address has 32 bits. A common mapping (from low to high bits) is: bits 2–0 are the offset within the 8 bytes, bits 13–3 the column (11 bits), bits 16–14 the bank (3 bits), bit 17 the rank, and bits 31–18 the row (14 bits).

Thus consecutive addresses first increase by column within one row (sequential access is a row hit), and only after a row of $2\,\mathrm{K} \times 8\,\mathrm{B} = 16\,\mathrm{KB}$ is used up does the access move to the next bank, so large sequential accesses can overlap across several banks. Real controllers also XOR the bank number with some row address bits so that accesses whose stride is an exact multiple of 16 KB are also spread over different banks, reducing row conflicts.
:::

### 11.6.2. Interleaving

The idea of making several banks (modules) work in parallel is older than DRAM, and there are three approaches in main memory design: one bank reading several words at a time (a wider data path), multi-bank interleaving (several banks working in turn), and multiported memory (several ports accessing simultaneously).

**Definition 11.6.3 (Interleaved Memory)** The addressing scheme that selects among $m$ banks by the low bits of the address, so that consecutive addresses fall in different banks in turn (address $a$ is in bank $a \bmod m$), is called **interleaved memory**, also called low-order interleaving; in contrast, the scheme that selects the bank by the high bits of the address, with each bank holding a contiguous range of addresses, is called sequential addressing (high-order interleaving).

An interleaved memory works in a **pipeline** fashion: one bank is started every bus transfer cycle $\tau$, and each bank has a cycle time $T$. As long as $m \ge T/\tau$, consecutive accesses can overlap across the banks, and one word is obtained every $\tau$.

**Example 11.6.2** There are 4 banks, each with cycle time $T = 200\,\mathrm{ns}$, the bus transfer cycle is $\tau = 50\,\mathrm{ns}$, and the word length is 32 bits. To read 4 consecutive words: with sequential addressing the 4 words are in the same bank and take $4T = 800\,\mathrm{ns}$; with interleaving the 4 banks start in turn and take $T + 3\tau = 350\,\mathrm{ns}$, giving bandwidths of $16\,\mathrm{B}/800\,\mathrm{ns} = 20\,\mathrm{MB/s}$ and $16\,\mathrm{B}/350\,\mathrm{ns} \approx 45.7\,\mathrm{MB/s}$ respectively. The advantage of sequential addressing is that a failure of one bank affects only a range of addresses and capacity is easy to expand; interleaving excels in bandwidth for consecutive accesses. The multiple banks and channels of DRAM are precisely a generalization of the idea of interleaving.
:::

### 11.6.3. Connecting Main Memory to the CPU

Main memory is connected to the processor and other components by three groups of buses:

- the address bus selects one storage cell of main memory (a byte or a word), and its number of bits determines the maximum addressable space: with byte addressing, a 20-bit address reaches 1 MiB and a 32-bit address reaches 4 GiB;
- the data bus carries data between components, and the product of its width and the number of transfers per second determines the maximum data throughput;
- the control bus indicates the type of bus cycle (memory read, memory write, I/O read, I/O write, **direct memory access**, and so on) and the moment at which the transfer completes.

**Definition 11.6.4 (Bandwidth)** The amount of data that a memory or bus can transfer per unit time is called its **bandwidth**, commonly measured in GB/s ($10^9$ bytes per second); the peak bandwidth equals the number of bytes per transfer (the data bus width) times the number of transfers per second.

Bandwidth and latency are two independent measures of a memory system: bandwidth can be raised by widening the bus, adding channels, or raising the transfer rate, while latency is bound by the physical processes in DRAM cells and arrays and has changed little over decades. The effective bandwidth a processor obtains from main memory is usually only 60%–80% of the peak, the loss coming from refresh, row conflicts, switching between reads and writes, and command overhead.

### 11.6.4. Memory Expansion

The capacity and width of a single memory chip often cannot meet the need, and several chips must be combined:

- Bit expansion: several chips in parallel, sharing address and control lines, with the data lines of the chips joined into a wider word. For example, two $1\,\mathrm{M} \times 16$-bit chips form $1\,\mathrm{M} \times 32$ bits (Example 11.4.1).
- Word expansion: several chips share the data lines, the low address lines, and the read/write control lines, and the high address bits generate each chip's chip select through a **decoder**, so that each chip is responsible for a range of addresses and the total capacity is the sum.
- Word-and-bit expansion: the two combined; first use bit expansion to form a group of the required word length, then use word expansion over several groups.

The number of chips needed is $\dfrac{\text{total capacity}}{\text{capacity of one chip}}$; the number of address lines connected to the chips is determined by the number of words of one chip, and the remaining high bits are used for chip select.

**Example 11.6.3** Build a $64\,\mathrm{K} \times 8$-bit memory from $16\,\mathrm{K} \times 4$-bit chips. The number of chips needed is $\frac{64\,\mathrm{K} \times 8}{16\,\mathrm{K} \times 4} = 8$: every two chips are bit-expanded into a $16\,\mathrm{K} \times 8$-bit group (one chip on D7–D4, one on D3–D0), and the four groups are word-expanded. 64 K cells need a 16-bit address A15–A0, of which A13–A0 go to all chips, and A15 and A14 go to a 2-to-4 decoder whose 4 outputs serve as the chip selects CS# of the 4 groups:

| A15 A14 | Group selected | Address range |
|---|---|---|
| 00 | group 0 | `0x0000`–`0x3FFF` |
| 01 | group 1 | `0x4000`–`0x7FFF` |
| 10 | group 2 | `0x8000`–`0xBFFF` |
| 11 | group 3 | `0xC000`–`0xFFFF` |

The write control WE# goes to all chips, and only the selected group responds.
:::

**Example 11.6.4** The lab system of Example 11.4.1 has two 32-bit SRAM groups, BaseRAM and ExtRAM, 4 MiB each, mapped to `0x80000000`–`0x803FFFFF` and `0x80400000`–`0x807FFFFF`. This is word expansion: the address decoder on the bus checks the high 10 bits of the address, selecting the controller of BaseRAM when `adr[31:22]` $=$ `0x200` and that of ExtRAM when it equals `0x201`, that is, it tests `(adr & 0xFFC00000) == 0x80000000` or `== 0x80400000`; each controller sends `adr[21:2]` to its own SRAM. Inside each group is the bit expansion of two 16-bit chips. The other addresses (such as `0x10000000`, where the serial port registers are) are decoded to other slaves, which is the hardware basis of **memory-mapped I/O** ([4.10.17](/4.10.17)).
:::

## 11.7. SDRAM and DDR

### 11.7.1. Synchronous DRAM

Every access to an asynchronous DRAM requires the controller to generate the edges of RAS# and CAS# according to nanosecond timing parameters, and the processor and memory must also synchronize through a **handshake**. From the mid-1990s DRAM switched to a synchronous interface.

**Definition 11.7.1 (Synchronous Dynamic Random-Access Memory)** A DRAM whose interface is synchronized by a clock, is controlled by commands (activate, read, write, precharge, refresh) rather than by strobe signals, and transfers data continuously in bursts is called a **synchronous DRAM**, or SDRAM for short.

An SDRAM samples commands and addresses at the rising edge of the clock: the ACT command carries a row address and a bank number and opens a row; the RD or WR command carries a column address, and data transfer begins after a fixed number of cycles; PRE closes a row; REF refreshes. After one RD command, several data items are transferred in succession (the burst length BL), and the controller need not supply an address for each, which is the main reason for the high bandwidth of SDRAM. The timing parameters are all in units of clock cycles and are often written as CL-$t_{\mathrm{RCD}}$-$t_{\mathrm{RP}}$: CL (CAS latency) is the number of cycles from the read command to the first data, $t_{\mathrm{RCD}}$ is the number of cycles from activate to the read or write command, and $t_{\mathrm{RP}}$ is the number of cycles for precharge. For example, the standard timing of DDR4-3200 is 22-22-22 with a clock period of 0.625 ns, so CL is 13.75 ns; DDR5-6400 has 52-52-52 with a clock period of 0.3125 ns, so CL is 16.25 ns. The cycle counts grow with each generation while their values in nanoseconds are almost unchanged: the latency of DRAM is determined by the storage array, and a faster interface does not shorten it.

### 11.7.2. DDR and Prefetch

**Definition 11.7.2 (Double Data Rate)** An SDRAM interface that transfers data on both the rising and falling edges of the clock, so that the data rate of each pin is twice the clock frequency, is called **double data rate**, or DDR for short.

The speed of the storage array itself has been only one to two hundred megahertz up to a few hundred megahertz for decades, yet the data rate of the interface has risen by dozens of times, thanks to prefetch: the array reads out $n$ times the pin width in parallel at once, and the interface circuit sends it out serially at high speed. DDR is 2n prefetch, DDR2 is 4n, DDR3 and DDR4 are 8n, and DDR5 is 16n (burst length 16). The data rate is usually expressed in MT/s (million transfers per second), and the number in the model name is that rate:

| Standard (year published by JEDEC) | Data rate | I/O clock | Array frequency | Prefetch | Voltage | Peak bandwidth of a 64-bit channel |
|---|---|---|---|---|---|---|
| SDR SDRAM PC133 | 133 MT/s | 133 MHz | 133 MHz | 1n | 3.3 V | 1.07 GB/s |
| DDR-400 (2000) | 400 MT/s | 200 MHz | 200 MHz | 2n | 2.5 V | 3.2 GB/s |
| DDR2-800 (2003) | 800 MT/s | 400 MHz | 200 MHz | 4n | 1.8 V | 6.4 GB/s |
| DDR3-1600 (2007) | 1600 MT/s | 800 MHz | 200 MHz | 8n | 1.5 V | 12.8 GB/s |
| DDR4-3200 (2012) | 3200 MT/s | 1600 MHz | 400 MHz | 8n | 1.2 V | 25.6 GB/s |
| DDR5-6400 (2020) | 6400 MT/s | 3200 MHz | 400 MHz | 16n | 1.1 V | 51.2 GB/s |
| DDR5-8800 (2024, JESD79-5C) | 8800 MT/s | 4400 MHz | 550 MHz | 16n | 1.1 V | 70.4 GB/s |

The voltage falls with each generation to control power; the lowest speed of each generation at its introduction is about the highest speed of the previous generation (DDR5 starts at 4800 MT/s). Commercial module names are based on peak bandwidth; for example, a DDR4-3200 module is called PC4-25600.

**Example 11.7.1** The peak bandwidth of a dual-channel DDR5-6400 system is $2 \times 8\,\mathrm{B} \times 6400 \times 10^6\,\mathrm{s^{-1}} = 102.4\,\mathrm{GB/s}$. A DDR5 DIMM is divided into two independent 32-bit subchannels, and one **burst transfer** moves $16 \times 4\,\mathrm{B} = 64\,\mathrm{B}$, exactly one cache block; with a 64-bit-wide channel and BL16, one burst would be 128 B, and the extra half is often wasted. One burst occupies the data lines for $16/(6.4 \times 10^9) = 2.5\,\mathrm{ns}$, far less than the CL of about 15 ns: only by having many requests in progress at once over many banks, subchannels, and channels can the peak bandwidth be approached.
:::

### 11.7.3. What Changed in DDR5

The main changes of DDR5 relative to DDR4 are:

- two independent 32-bit subchannels per DIMM (40 bits each with ECC), burst length 16, and the number of banks increased to 32;
- on-die ECC: inside each chip, 8 check bits are appended to every 128 bits of data, and a **Hamming code** corrects single-bit errors ([4.10.4](/4.10.4#sec-4.4.3)). It protects only the cells inside the chip, compensating for the rising error rate as cells shrink; it is invisible to the system and cannot replace the extra ECC chips that server memory carries on the DIMM (which is correction on the controller side and can correct the failure of an entire chip);
- the power management IC (PMIC) moves from the motherboard onto the DIMM and generates voltages such as 1.1 V close to the chips;
- same-bank refresh and more bank groups, to reduce the effect of refresh and access conflicts.

To still allow several DIMMs at higher speeds, servers have begun to use MRDIMM (multiplexed rank DIMM, in which data buffer chips on the DIMM let two ranks transfer alternately, doubling the channel rate; the first generation reaches 8800 MT/s), and high-speed desktop modules add a clock driver chip on the DIMM (CUDIMM). Beyond the memory channels, *Compute Express Link* (CXL) uses the physical layer of PCIe to attach memory expansion devices, adding capacity and bandwidth to servers at a latency about a hundred nanoseconds higher than local DRAM ([4.10.16](/4.10.16)).

### 11.7.4. Other DRAM Types

The same DRAM storage array, with different interfaces and packages, has given rise to several standards for different uses:

| Type | Use | Characteristics | Order of magnitude of the current generation |
|---|---|---|---|
| DDR | desktops, servers | plugged into DIMMs, large capacity | DDR5, 4800–8800 MT/s |
| LPDDR | phones, laptops, some server processors | low voltage, soldered or packaged together with the processor, short wires, low power | LPDDR5X products reach about 10.7 Gb/s per pin; LPDDR6 was published in 2025 |
| GDDR | graphics cards, game consoles | 32 bits wide per chip, very high rate per pin, chips soldered on the card next to the GPU | GDDR7 (2024), PAM3 signaling, from 28–32 Gb/s per pin, over 100 GB/s per chip |
| HBM | AI accelerators, high-performance computing | several layers of DRAM dies stacked in three dimensions, very wide interface | HBM3E about 1.2 TB/s per stack, HBM4 about 2 TB/s |

**Definition 11.7.3 (High Bandwidth Memory)** A DRAM in which several layers of DRAM dies are stacked vertically with through-silicon vias (TSVs) into one stack, and which is packaged together with the processor over a silicon interposer through an interface thousands of bits wide, is called **high bandwidth memory**, or HBM for short.

HBM trades width for speed: HBM3 (2022) has a 1024-bit interface per stack at 6.4 Gb/s per pin, for a bandwidth of 819 GB/s; HBM3E raises the per-pin rate to over 9 Gb/s, and a 12-high stack holds 36 GB; HBM4, published in 2025, widens the interface to 2048 bits, gives each stack a bandwidth of about 2 TB/s, and allows up to 16 layers. A data-center GPU is usually surrounded by 6–8 stacks, for a total bandwidth on the order of 8 TB/s, nearly a hundred times that of a dual-channel DDR5 desktop. When a large language model generates each token during inference, it must read all its parameters from memory once, so its speed is often limited by memory bandwidth rather than by compute, which is why HBM is in short supply ([4.7](/4.7)). The price of HBM is a cost per GB several times that of DDR, and its capacity is limited by package area.

## 11.8. Comparison of Memory Technologies

| | SRAM | DRAM | NAND flash | Hard disk |
|---|---|---|---|---|
| Storage principle | bistable circuit (6 transistors) | capacitor charge (1 transistor, 1 capacitor) | charge in a floating gate or charge-trap layer, 1–4 bits per cell | magnetization direction of magnetic domains on the platter |
| Volatility | volatile | volatile, needs refresh | non-volatile | non-volatile |
| Read | nondestructive | destructive, regenerated automatically | nondestructive | nondestructive |
| Access time | about 1 ns (on-chip) | about 15–50 ns (chip), about 100 ns as seen by the processor | read of a page tens of microseconds, write hundreds of microseconds, erase several milliseconds | 5–10 ms (seek and rotation) |
| Access method | random | random (faster on a row buffer hit) | read and write by page, erase by block | direct access |
| Write endurance | unlimited | unlimited | limited (hundreds to tens of thousands of erase/write cycles) | mechanical lifetime |
| Price per GB (order of magnitude) | not sold separately; on-chip area is the most expensive | a few dollars | below about 0.1 dollars | about 0.02 dollars |
| Use | cache, register file | main memory, graphics memory | solid-state drives, phone storage, firmware | bulk data storage and backup |

From left to right, speed falls by several orders of magnitude and so does price per bit, and the memory hierarchy stacks them in exactly this order. The structure and performance of flash memory and hard disks are discussed in [4.10.15](/4.10.15).

## Summary

| Topic | Key points |
|---|---|
| Role | the stored program makes memory central to the computer; the speed gap between processor and DRAM makes the memory system decide performance (Example 11.1.1, Example 11.1.2) |
| Classification | medium: semiconductor, magnetic, optical; access method: random, sequential, direct, by content; volatile and non-volatile; the ROM family and flash |
| Memory hierarchy | Definition 11.3.1: registers, cache, main memory, secondary storage; based on locality; $\bar t = t_1 + m t_2$; coherence and inclusion are idealized principles that real systems relax |
| SRAM | 6-transistor bistable cell, nondestructive read, no refresh, fast but expensive; two-dimensional decoding; $t_{\mathrm{AA}}$, $t_{\mathrm{SA}}$, $t_{\mathrm{SD}}$, $t_{\mathrm{HD}}$ of asynchronous SRAM; the controller uses a state machine to convert bus requests into pin timing |
| DRAM | 1T1C cell, read by charge sharing, destructive read with regeneration; refresh: burst, distributed, asynchronous, and in DDR the controller issues REF every $t_{\mathrm{REFI}}$; multiplexed row and column addresses; $t_{\mathrm{RAC}}$ and $t_{\mathrm{RC}}$; row buffer: hit, empty, conflict |
| Organization | channel, DIMM, rank, chip, bank, row and column; address mapping; interleaving $T + (n-1)\tau$; bit expansion, word expansion, and chip-select decoding |
| SDRAM and DDR | synchronous command interface and bursts; double-edge transfer and prefetch; DDR up to DDR5-8800; subchannels, BL16, on-die ECC, and PMIC of DDR5; LPDDR, GDDR, HBM |
| Comparison | SRAM, DRAM, flash, hard disk: each differs by several orders of magnitude in speed and price per bit |

## Questions

1. What does the principle of locality of programs state? Why can a memory hierarchy achieve high speed, large capacity, and low cost at the same time?

   **Answer** Locality means that during a period of time the accesses of a program concentrate on a small number of instructions and data: temporal locality is that what was accessed recently is likely to be accessed again, and spatial locality is that cells near an accessed cell are likely to be accessed soon. A memory hierarchy places the small amount of currently used information in the small, fast upper level, so that most accesses are completed there and the average access time is close to that of the upper level; all the information is stored in the large, cheap lower level, so the total capacity and cost per bit are close to those of the lower level. If a program has no locality, the **miss rate** of the upper level is high, the average access time approaches that of the slowest level, and the hierarchy fails.

2. Each bank of a DDR4 chip has 65536 rows, and all rows must be refreshed within 64 ms. If the controller issues one REF command every 7.8 μs on average, how many rows of each bank must each command refresh? With burst refresh at 50 ns per row, what fraction of time is the memory dead?

   **Answer** In 64 ms, $64\,\mathrm{ms}/7.8\,\mu\mathrm{s} \approx 8192$ REF commands are issued, each refreshing $65536/8192 = 8$ rows (all banks simultaneously). With burst refresh, all banks work in parallel and each refreshes 65536 rows, taking $65536 \times 50\,\mathrm{ns} \approx 3.28\,\mathrm{ms}$, about 5.1% of 64 ms, and during these 3.28 ms no access is possible at all, which is unacceptable for a processor; therefore DDR uses refresh commands distributed over the whole refresh period.

3. A 1 Gb x8 DRAM chip has 8 banks, each with 16384 rows. How many columns does each row have? With multiplexed row and column addresses, how many address lines and bank address lines does the chip need at least?

   **Answer** Each bank has $2^{30}/8 = 2^{27}$ bits and each row has $2^{27}/2^{14} = 2^{13}$ bits, that is, $2^{13}/8 = 1024$ columns (8 bits per column). The row address has 14 bits and the column address 10 bits; with multiplexing, the number of address lines is the larger of the two, 14, plus 3 bank address lines.

4. How many chips are needed to build a $32\,\mathrm{K} \times 16$-bit memory from $8\,\mathrm{K} \times 8$-bit chips? How are the address lines and chip selects connected?

   **Answer** $\frac{32\,\mathrm{K} \times 16}{8\,\mathrm{K} \times 8} = 8$ chips are needed: every two chips are bit-expanded into an $8\,\mathrm{K} \times 16$-bit group, and four groups are word-expanded. A 15-bit address A14–A0 is needed in total: A12–A0 go to all chips, A14 and A13 go to a 2-to-4 decoder whose 4 outputs are the chip selects of the groups; in each group one chip connects to D15–D8 and the other to D7–D0.

5. Why does DDR5 divide a DIMM into two 32-bit subchannels?

   **Answer** DDR5 raises the prefetch and burst length to 16. If the channel were still 64 bits wide, one burst would transfer 128 B, while the cache block of the processor is 64 B, so half of the data would be wasted or the burst would have to be truncated. With two 32-bit subchannels, one burst is exactly 64 B; the two subchannels accept commands independently and serve two requests at the same time, increasing parallelism and effective bandwidth. The cost is more command and address lines.

6. With 4 banks low-order interleaved, each with a cycle time of 200 ns, a bus transfer cycle of 50 ns, and a word length of 32 bits, how long does it take to read 16 consecutive words with interleaved and with sequential addressing, and what are the bandwidths?

   **Answer** Interleaved: $T + (n-1)\tau = 200 + 15 \times 50 = 950\,\mathrm{ns}$, bandwidth $64\,\mathrm{B}/950\,\mathrm{ns} \approx 67.4\,\mathrm{MB/s}$. Sequential: $16 \times 200 = 3200\,\mathrm{ns}$, bandwidth $64\,\mathrm{B}/3200\,\mathrm{ns} = 20\,\mathrm{MB/s}$. Since $T/\tau = 4 = m$, the interleaved banks are exactly enough to let the bus transfer one word every cycle.

7. The SRAM controller of Example 11.4.1 latches the data only at the end of READ_2. If the clock is changed to 100 MHz (period 10 ns) and the SRAM has $t_{\mathrm{AA}} = 10\,\mathrm{ns}$, is this state machine still correct? What else must be considered?

   **Answer** READ and READ_2 together last 20 ns, longer than $t_{\mathrm{AA}}$, which is sufficient from the SRAM's own timing. But the delay of the FPGA output pins, the delay of the board traces, and the setup time from the input pin to the register must also be counted; together they may amount to several nanoseconds, so a timing analysis tool must confirm it, and if not satisfied, a wait state is added. For writes, the low pulse of WE# lasts only one cycle (10 ns), and one must check that it is no less than $t_{\mathrm{PWE}}$ and that the setup time of the data relative to the rising edge of WE# also meets $t_{\mathrm{SD}}$. In addition, switching OE# and the direction of the data bus must avoid the FPGA and the SRAM driving the data lines at the same time (bus contention), for example by deasserting OE# for one cycle in the write cycle after a read before driving the data lines; in this example OE# is active only in the read states and is high in the write states, which satisfies this.

8. There are 6 possible orders of the triple loop in Example 11.1.2. For a matrix stored in row-major order, which order gives the innermost loop the best locality, and which the worst?

   **Answer** Look at the position of the innermost loop variable in each array: for `i-k-j` and `k-i-j` the innermost variable is `j`, and `B[k][j]` and `C[i][j]` are both accessed consecutively along rows while `A[i][k]` is fixed, which gives the best locality; for `i-j-k` and `j-i-k` the innermost variable is `k`, with `A[i][k]` along a row and `B[k][j]` along a column, which is intermediate; for `j-k-i` and `k-j-i` the innermost variable is `i`, and both `A[i][k]` and `C[i][j]` are accessed along columns, which gives the worst locality.
