---
title: "Building a Computer: A RISC-V Lab System"
description: "A RISC-V computer built on an FPGA from the components of the preceding chapters, able to run a monitor program: the hardware platform (FPGA, two SRAM banks, serial port) and the address map, the monitor program and the emulator; the SoC structure with two Wishbone masters for fetch and data access, an arbiter, address decoding and multiplexing, and SRAM, serial, and timer slaves; freezing the five-stage pipeline during multicycle bus accesses, the master state machine, the pipeline controller, and the effect of the bus on CPI; notes on CSRs, exceptions, timer interrupts, paging, and caches; simulation, the integrated logic analyzer, and common coding problems; performance measurement and an NPU on the bus."
source_hash: 3a3f04536430
---

The previous chapters discussed the components of a computer one at a time: the instruction set ([4.10.2](/4.10.2), [4.10.3](/4.10.3)), the datapath and controller ([4.10.6](/4.10.6), [4.10.7](/4.10.7)), the pipeline and its hazards ([4.10.8](/4.10.8), [4.10.9](/4.10.9)), exceptions and interrupts ([4.10.10](/4.10.10)), memory and caches ([4.10.11](/4.10.11)–[4.10.13](/4.10.13)), **virtual memory** ([4.10.14](/4.10.14)), and **buses** with input and output ([4.10.16](/4.10.16)–[4.10.18](/4.10.18)). This chapter assembles them. On an **FPGA** we design a complete RISC-V computer in **SystemVerilog**, with a processor, memory, and a serial port. It runs a monitor program that interacts with a terminal on a PC; further, it can handle interrupts, run user programs under paging, and even run a small **operating system**. This is where the course goal of "designing a computer" comes to rest. FPGAs, hardware description languages, testbenches, and the design flow are covered in [4.9.9](/4.9.9); here we discuss only the problems that appear when components are integrated into a system: how the address space is divided, how the components are connected, how the pipeline cooperates with bus accesses that take several cycles, and how to debug.

## 19.1. The Platform and the Monitor Program

### 19.1.1. Hardware Platform

The lab computer consists of one FPGA and a few chips around it:

| Component | Specification | Purpose |
|---|---|---|
| FPGA | AMD (Xilinx) Artix-7 XC7A100T | Implements the processor, the bus, and the controllers |
| BaseRAM | Two $1\,\mathrm{M} \times 16$-bit **SRAM** chips widened to 32 bits, $4\,\mathrm{MiB}$ | Holds the code of the monitor program and of user programs |
| ExtRAM | Same, $4\,\mathrm{MiB}$ | Holds data |
| Serial port | TxD and RxD routed directly from FPGA pins; also a separate serial controller chip that shares the low 8 data lines with BaseRAM | Communication with the PC; the only input and output channel of the monitor program |
| Clock | Two crystals, $50\,\mathrm{MHz}$ and $11.0592\,\mathrm{MHz}$ | System clock; the latter is an integer multiple of 115200 ([4.10.18](/4.10.18#sec-18.2.3)) |
| Other | $4\,\mathrm{M} \times 16$-bit Flash, 32 DIP switches, push buttons, 16 LEDs, seven-segment displays, HDMI output, Ethernet and USB controller chips | Extensions and debugging |

The organization of the two SRAMs, their SRAM controllers, and the address decoding are given in Example 11.4.1 and Example 11.6.4. The low 8 data lines of BaseRAM are also connected to the separate serial controller chip; the two share these 8 wires and drive them in turn through **tri-state buffers**. When the serial port wired directly to the FPGA is used, the read and write enables of that chip must be held inactive at all times; otherwise it drives the data lines at the same time as the SRAM, and the values read show contention or unknown values (X).

### 19.1.2. Address Space

The processor sees a 32-bit physical **address space**, and each component occupies a segment of it by **memory-mapped I/O** ([4.10.17](/4.10.17#sec-17.2)):

| Address range | Size | Component | Purpose |
|---|---|---|---|
| `0x8000_0000`–`0x800F_FFFF` | 1 MiB | BaseRAM | Code of the monitor program (execution starts at `0x8000_0000` after reset) |
| `0x8010_0000`–`0x803F_FFFF` | 3 MiB | BaseRAM | Code of user programs |
| `0x8040_0000`–`0x807E_FFFF` | 4 MiB − 64 KiB | ExtRAM | Data of user programs |
| `0x807F_0000`–`0x807F_FFFF` | 64 KiB | ExtRAM | Data of the monitor program (the area where user registers are saved, the stack, page tables) |
| `0x1000_0000`–`0x1000_0007` | 8 B | Serial controller | `0x1000_0000` data register (receive when read, transmit when written); `0x1000_0005` status register, bit 5 set means ready to transmit, bit 0 set means data received |
| `0x0200_4000`, `0x0200_BFF8` | 8 B each | Timer | `mtimecmp` and `mtime` (an extension, using the CLINT layout, [4.10.10](/4.10.10#sec-10.6.1)) |

The layout of the serial registers is the same as that of the 16550 ([4.10.18](/4.10.18#sec-18.2.5)), so the same monitor program runs both on the FPGA and on the `virt` platform of QEMU.

### 19.1.3. The Monitor Program

**Definition 19.1.1 (Monitor Program)** A minimal piece of system software that resides in the memory of a computer and, through a simple command interface, lets the user inspect and modify registers and memory and load and run user programs is called a **monitor program**.

A monitor program is the most basic system software on early computers and on today's single-board computers and embedded systems. It is much simpler than an operating system: it has no abstraction of processes, file systems, or **device drivers**, and it sends and receives commands over the serial port by **polling** only. The monitor program of the lab system is written in RISC-V assembly and has two parts: a kernel running on the FPGA and a terminal program running on the PC. The kernel implements only a few primitives, and the terminal builds more convenient commands on top of them:

| Command | Effect |
|---|---|
| R | Show the registers of the user program (`x1`–`x31`, saved in the data area of the monitor before and after the user program runs) |
| D | Show a range of memory starting at an address |
| A | Write an assembly program at an address: the terminal assembles the typed statements into machine code and writes it into memory over the serial port |
| U | Disassemble a range of memory starting at an address: the terminal reads the memory and disassembles it on the PC |
| G | Run the user program from an address and return to the monitor when it finishes; the terminal records the running time |

At startup the kernel initializes the stack and the register save area, sends a welcome line over the serial port, and enters a "read command, execute, reply" loop. The monitor comes in several versions that place progressively higher demands on the processor:

| Version | Features the processor must implement | Instructions ([4.10.3](/4.10.3#sec-3.1.2)) |
|---|---|---|
| Basic | The 19 instructions of RV32I; user programs run in M mode and return to the monitor with `ret` | 19 |
| Interrupts and exceptions | Two privilege levels (M and U), CSRs, exceptions and timer interrupts; user programs run in U mode and use `ecall` to ask the monitor to print a character | Add `csrrw`, `csrrs`, `csrrc`, `ecall`, `ebreak`, `mret` |
| Page table | Sv32 paging; user programs run at **virtual address** `0x0` (mapped to physical address `0x8010_0000`) | Add `sfence.vma` |

Before writing the processor, we can first run the monitor on a RISC-V computer emulated by QEMU, to become familiar with its commands and with how user programs are written. Once the processor is built, the same kernel image is written to the start of BaseRAM and runs after reset. The emulator also provides a reference: the same user program run on the emulator and on our own processor must produce the same register values.

## 19.2. The System on a Chip

### 19.2.1. Structure

**Definition 19.2.1 (System on a Chip)** An integrated circuit that integrates processor cores, memory controllers, an on-chip bus or interconnect, and peripheral controllers on one chip to form a complete computer system is called a **system on a chip** (SoC).

The main chip of a phone, a tablet, or most embedded devices is an SoC: besides the CPU cores it integrates a GPU, an NPU, memory controllers, display controllers, and various interfaces, leaving only the DRAM and a few peripheral chips off chip. The lab computer implements a minimal SoC in the FPGA:

```mermaid
flowchart LR
  subgraph CPU["Five-stage pipelined CPU"]
    IFM["Wishbone master<br/>of the IF stage"]
    MEMM["Wishbone master<br/>of the MEM stage"]
    IRQ["Interrupt-pending<br/>bits mip"]
  end
  IFM --> ARB["Arbiter"]
  MEMM --> ARB
  ARB --> MUX["Address decoding<br/>and multiplexing"]
  MUX --> S0["BaseRAM controller"]
  MUX --> S1["ExtRAM controller"]
  MUX --> S2["Serial controller"]
  MUX --> S3["Timer<br/>mtime, mtimecmp"]
  S0 --- R0["Off-chip SRAM × 2"]
  S1 --- R1["Off-chip SRAM × 2"]
  S2 --- U0["TxD / RxD"]
  S2 -. "data received (external interrupt)" .-> IRQ
  S3 -. "MTIP (timer interrupt)" .-> IRQ
```

- The processor has two interfaces acting as **bus masters** on the **Wishbone bus** ([4.10.16](/4.10.16#sec-16.7.3)): the IF stage uses one to fetch instructions, and the MEM stage uses the other to execute loads and stores.
- The two masters share one bus through an arbiter (**bus arbitration**, [4.10.16](/4.10.16#sec-16.5)). With only one memory port, instruction fetch and data access cannot take place at the same time; this is exactly the memory **structural hazard** discussed in [4.10.9](/4.10.9#sec-9.1.3), and here it is resolved by the arbiter together with pipeline stalls.
- On the other side of the bus is address decoding and multiplexing ([4.10.16](/4.10.16#sec-16.7.4)): according to the high bits of the address, a request is sent to one **bus slave**, and its data and acknowledge are returned to the master. An address that falls into a hole should produce an error acknowledge or return 0; it must not leave the master waiting forever for ACK.
- The slaves are the two SRAM controllers for BaseRAM and ExtRAM (Example 11.4.1), the serial controller ([4.10.18](/4.10.18#sec-18.2.6)), and, among the extensions, the timer.

One key point of the arbiter is that once a master has obtained the bus, it keeps it until it deasserts CYC; the bus cannot be handed to the other master in the middle, because that would interrupt the request in progress and violate the Wishbone rules. A simple arbiter for two masters can be written as follows:

```systemverilog
// Two Wishbone masters share one bus. MEM has priority (its instruction is older);
// the grant changes only when the current owner is not in a bus cycle.
logic grant_if;                                  // 0: MEM master owns the bus, 1: IF master

always_ff @(posedge clk)
  if (rst)                                     grant_if <= 1'b0;
  else if (!(grant_if ? if_cyc : mem_cyc))     grant_if <= !mem_cyc && if_cyc;

assign bus_cyc = grant_if ? if_cyc : mem_cyc;
assign bus_stb = grant_if ? if_stb : mem_stb;
assign bus_adr = grant_if ? if_adr : mem_adr;   // likewise WE, DAT_O and SEL
assign if_ack  =  grant_if & bus_ack;            // a waiting master sees no ACK
assign mem_ack = ~grant_if & bus_ack;
```

A master that has not obtained the bus keeps its CYC and STB asserted but receives no ACK, so it simply waits.

### 19.2.2. The Master State Machine

The master interface on the processor side is a three-state **finite-state machine**:

- IDLE: when the instruction in this stage needs the bus, latch the address, the read/write flag, the write data, and the byte selects into registers, assert CYC and STB, and go to ACTION;
- ACTION: hold the request unchanged and wait for ACK; on the rising edge at which ACK is asserted, save the data read, deassert CYC and STB, and go to DONE;
- DONE: the result is now available; return to IDLE only after the pipeline advances and the instruction has left this stage.

```systemverilog
// Wishbone master of the MEM stage. `req` is high while the instruction in MEM needs the bus;
// `advance` is high in the cycle in which the pipeline moves forward.
typedef enum logic [1:0] {IDLE, ACTION, DONE} wbm_state_t;
wbm_state_t st;

always_ff @(posedge clk) begin
  if (rst) begin
    st <= IDLE;  wb_cyc_o <= 1'b0;  wb_stb_o <= 1'b0;
  end else case (st)
    IDLE:   if (req) begin
              wb_adr_o <= {addr[31:2], 2'b00};   // word address; the byte lane is in SEL
              wb_sel_o <= sel;                   // e.g. 4'b0010 for a byte at addr[1:0] = 1
              wb_we_o  <= we;
              wb_dat_o <= wdata << (8 * addr[1:0]);
              wb_cyc_o <= 1'b1;  wb_stb_o <= 1'b1;
              st <= ACTION;
            end
    ACTION: if (wb_ack_i) begin
              rdata    <= wb_dat_i;              // sampled on the completing edge only
              wb_cyc_o <= 1'b0;  wb_stb_o <= 1'b0;
              st <= DONE;
            end
    DONE:   if (advance) st <= IDLE;             // the instruction leaves the MEM stage
  endcase
end

assign mem_busy = req && (st != DONE);
```

The DONE state has two purposes. First, it pulls CYC and STB low for at least one cycle between two requests, satisfying the simplifying assumption about slaves ([4.10.16](/4.10.16#sec-16.7.3)). Second, and more important, it remembers that the access for this instruction has completed: the pipeline may remain frozen for another reason (the IF stage is still waiting for an instruction), in which case the MEM stage still holds the same instruction, and if the master returned to IDLE it would perform the access again. Repeating a read or write is harmless for SRAM but not for device registers: writing the data register of the serial port twice sends one character twice, and reading it twice drops a received character. Reads and writes of device registers have side effects, and this is the fundamental difference between memory-mapped I/O and ordinary memory.

Byte and halfword accesses must handle the byte lanes. `sb` shifts the data onto the byte designated by the low two address bits, and only the corresponding bit of `SEL` is 1; `lb` and `lbu` read back the whole word, shift it right according to the low two address bits, and then sign-extend or zero-extend. Reading the serial status register at `0x1000_0005` works this way: `SEL = 0010`, and the status is on `DAT_I[15:8]` ([4.10.18](/4.10.18#sec-18.2.6)).

## 19.3. Implementing the Five-Stage Pipelined CPU

### 19.3.1. From Single Cycle to Pipeline

The processor follows the five-stage pipeline of [4.10.8](/4.10.8). Control signals are generated in the ID stage and passed from stage to stage with the instruction through the **pipeline registers** ([4.10.8](/4.10.8#sec-8.6)); in the design we work backward from the WB stage to see which signals each stage needs (Example 8.4.2). **Data hazards** are resolved by **forwarding** and by load-use stalls, and control hazards by predicting not taken and by a **flush**; the hazard detection unit generates the stall and bubble signals for each pipeline register ([4.10.9](/4.10.9#sec-9.2.4)). We recommend first building a version that executes all instructions correctly (even if every instruction stalls until the previous one has written back), then adding forwarding step by step, regressing each step on the same set of test programs.

The lab system differs from the textbook pipeline in one important way. A textbook assumes that the instruction memory and the data memory complete a read or write in one cycle, whereas here both instruction fetch and data access go through the Wishbone bus to off-chip SRAM, take at least three or four cycles each, and share one bus.

### 19.3.2. Freezing the Whole Pipeline While Waiting for the Bus

The simplest correct approach is this: as long as the master of the IF stage or of the MEM stage is still waiting, freeze the whole pipeline, that is, all pipeline registers and the PC keep their values (stall everything). Only in a cycle in which both masters are done (in DONE or not needing the bus) does the pipeline advance one step, and the bubbles and flushes produced by the hazard unit take effect only in that cycle.

```systemverilog
// Stall and bubble controls for PC, IF/ID, ID/EX, EX/MEM and MEM/WB (registers as in 4.10.8).
module pipeline_ctrl (
  input  logic if_busy, mem_busy,   // a Wishbone master is still waiting for ACK
  input  logic trap,                // an exception or interrupt is taken in MEM
  input  logic ex_redirect,         // a taken branch or a jump resolved in EX
  input  logic load_use,            // from the hazard unit of 4.10.9
  output logic stall_pc, stall_if_id, stall_id_ex, stall_ex_mem, stall_mem_wb,
  output logic bubble_if_id, bubble_id_ex, bubble_ex_mem, bubble_mem_wb,
  output logic advance
);
  always_comb begin
    {stall_pc, stall_if_id, stall_id_ex, stall_ex_mem, stall_mem_wb} = '0;
    {bubble_if_id, bubble_id_ex, bubble_ex_mem, bubble_mem_wb}       = '0;
    advance = !(if_busy || mem_busy);
    if (!advance) begin
      // freeze: no bubble here, because a bubble would override the stall
      {stall_pc, stall_if_id, stall_id_ex, stall_ex_mem, stall_mem_wb} = '1;
    end else if (trap) begin
      // squash the trapping instruction and all younger ones; PC <- mtvec
      {bubble_if_id, bubble_id_ex, bubble_ex_mem, bubble_mem_wb} = '1;
    end else if (ex_redirect) begin
      bubble_if_id = 1'b1;          // the two wrong-path instructions
      bubble_id_ex = 1'b1;
    end else if (load_use) begin
      stall_pc     = 1'b1;
      stall_if_id  = 1'b1;
      bubble_id_ex = 1'b1;
    end
  end
endmodule
```

Freezing is simple because, during the freeze, the stages hold the same instructions, so the hazard conditions are computed from unchanged state, and the cycle in which the pipeline advances reaches the same conclusion again. For example, suppose a branch is resolved as taken in the EX stage while the IF stage is fetching the instruction after it (on the wrong path): the pipeline first freezes until the fetch completes, then in the advancing cycle turns the instruction just fetched into a bubble and changes the PC to the target address, so the wrongly fetched instruction is discarded naturally. Note that in the pipeline registers of [4.10.8](/4.10.8#sec-8.6), bubble takes precedence when stall and bubble are both asserted, so the controller must never output a bubble during a freeze.

A more aggressive approach stalls only the parts that must wait: while the IF stage waits, the later instructions keep advancing and bubbles are sent into the ID stage; while the MEM stage waits, only the MEM stage and the stages before it are frozen and bubbles are sent into the WB stage. But fetch and data access cannot overlap on a single bus anyway, so the gain is small while the control logic becomes much more complicated (it must remember states such as "the instruction being fetched is already void"). The first version should therefore freeze the whole pipeline.

### 19.3.3. The Effect of the Bus on Performance

**Example 19.3.1** Suppose each bus access (instruction fetch or data access) takes 4 cycles on average and fetch and data access cannot overlap. Loads and stores make up $35\%$ of the program, load-use hazards occur $0.05$ times per instruction on average, and taken branches and jumps occur $0.12$ times per instruction, each flushing 2 instructions.

Every time the pipeline advances one step it fetches one instruction (when stalled, the PC does not change and the same instruction is fetched again; flushed instructions have also been fetched). Each instruction therefore corresponds to $1 + 0.05 + 2 \times 0.12 = 1.29$ steps on average, each step takes 4 cycles to fetch, and a load or store occupies the bus for another 4 cycles. Hence

$$
\mathrm{CPI} \approx 1.29 \times 4 + 0.35 \times 4 = 6.56,
$$
which at $50\,\mathrm{MHz}$ is about $7.6$ million instructions per second. If an instruction cache is added that delivers an instruction in one cycle on a hit without using the bus, then, ignoring misses, $\mathrm{CPI} \approx 1.29 + 0.35 \times 4 = 2.69$, a speedup of $6.56 / 2.69 \approx 2.4$; if a data cache is added as well, so that data accesses also mostly complete in one cycle, the CPI approaches the ideal $1.29$.

:::

We see that in such a system the performance is limited first by memory, not by the number of pipeline stages. This is exactly the motivation for the memory hierarchy and the **cache** in [4.10.11](/4.10.11).

## 19.4. Extensions

Once the processor can run the basic version of the monitor program, the following extensions can be added in order, each corresponding to an earlier chapter.

### 19.4.1. CSRs and Exceptions

1. Implement the CSRs and the CSR instructions ([4.10.10](/4.10.10#sec-10.4.3)). The CSR address space is sparse, so one only needs to implement, one by one, the registers actually used: `mstatus`, `mtvec`, `mepc`, `mcause`, `mtval`, `mscratch`, `mie`, `mip` ([4.10.10](/4.10.10#sec-10.5.1)). To avoid **data hazards** between CSRs, put the CSR read and write in the same stage. In the MEM stage, the value read is available only at the end of the stage, like a load, so later instructions stall as for a load-use hazard; in the EX stage, one must prevent an earlier instruction that later raises an exception from leaving a wrong modification behind.
2. Choose the commit point of exceptions and implement **precise exceptions** ([4.10.10](/4.10.10#sec-10.3.2)): an exception detected in any stage travels with the instruction to the commit point and is taken there. When taking it, write `mepc` (the PC of the faulting instruction), `mcause`, and `mtval`, update MPIE, MIE, and MPP of `mstatus`, flush the pipeline, and set the PC to `mtvec` (Algorithm 10.5.1); `mret` restores the state according to Algorithm 10.5.2. Stages before the commit point must not produce irreversible side effects: if the commit is in the MEM stage, a jump or CSR write in the EX stage takes effect only after the MEM stage confirms that there is no exception; stores and reads or writes of device registers must likewise not be issued before the exception check.
3. Test with the monitor: an `ecall` in a user program should trap into the monitor and print a character, and an illegal instruction should be reported.

### 19.4.2. Interrupts

An interrupt does not belong to any instruction. In the implementation, the IF or ID stage can check whether there is an enabled pending interrupt; if so, the current instruction is tagged as "interrupted" and flows to the commit point like an exception, where it is taken. That instruction itself is voided, and `mepc` is its address ([4.10.10](/4.10.10#sec-10.3.4)). There are two interrupt sources:

- Timer interrupt: `mtime` and `mtimecmp` are memory-mapped registers ([4.10.10](/4.10.10#sec-10.6.1)), implemented as a slave on the bus. `mtime` increments every cycle (or at a fixed divided rate), and `mip.MTIP` is set when `mtime` $\ge$ `mtimecmp`. With it the monitor can implement time sharing and regain control when a user program falls into an infinite loop.
- Serial interrupt: the serial controller raises an interrupt request when it receives data, connected to `mip.MEIP`. The system has only this one external interrupt source, so no **interrupt controller** such as a PLIC ([4.10.10](/4.10.10#sec-10.9)) is needed; the handler simply reads the data register of the serial port, and the request is deasserted by the read.

### 19.4.3. Paging and the TLB

Implement Sv32 paging ([4.10.14](/4.10.14#sec-14.5.6)): in the memory-access state machines of the IF and MEM stages, when `satp.MODE` is 1 and the privilege level is below M, first read the two-level **page table** according to Algorithm 14.5.1 and check the permissions, then access the bus with the **physical address**; a page fault raises the corresponding exception. The master state machine then gains two states between IDLE and ACTION, "read the first-level page table entry" and "read the second-level page table entry", so each memory access takes two more bus accesses, and a small fully associative **translation lookaside buffer** (TLB) should be added right away; `sfence.vma` flushes it.

### 19.4.4. Cache

The cache controller is likewise a finite-state machine ([4.10.13](/4.10.13#sec-13.8.2)), located between the pipeline and the bus master: on a hit it delivers data in one cycle, and on a miss the master reads a block from SRAM. Two points need particular attention:

- Addresses of device registers (serial port, timer) must not go through the cache; otherwise reading a status register would always return a stale value ([4.10.17](/4.10.17#sec-17.2)). The address decoding must distinguish cacheable from uncacheable regions.
- The A command of the monitor writes instructions into memory as data, and the G command then executes them. The writes go through the data path (the data cache, or directly to SRAM), whereas instruction fetch reads from the instruction cache, which may still hold old contents. RISC-V leaves this to software: after writing instructions, execute `fence.i` (the Zifencei extension); when executing it, the hardware writes back the dirty blocks of the data cache and invalidates the whole instruction cache. A processor with an instruction cache must implement `fence.i`, and the monitor must execute it before the G command.

New instructions can also be added (for example `andn`, `clz`, `cpop`, and `max` from the bit-manipulation extension Zbb). This involves only the decoder and the **ALU** and is a good way to check whether the datapath design is clean. Dynamic **branch prediction** ([4.10.9](/4.10.9#sec-9.4)) can also be added to reduce the flush penalty in Example 19.3.1.

## 19.5. Debugging

### 19.5.1. Simulation

The vast majority of errors should be found in simulation ([4.9.9](/4.9.9#sec-9.8)). The **testbench** of the processor must include simulation models of the SRAM and the serial port: the SRAM model reads the image of the monitor program from a file, and the serial model decodes the waveform on TxD into characters and prints them; it can also send commands to RxD with UART timing. In the waveforms, pay special attention to signals that are still unknown (X) after reset (most likely a register without reset, or multiple drivers) and to high impedance (Z) (most likely an unconnected signal).

When debugging the pipeline, the most effective method is to have the simulation print, for every instruction committed in the WB stage, its PC and the register it writes, and compare this instruction by instruction with the execution trace of an emulator (such as QEMU or Spike) running the same program; the first difference is where the error lies. This is **differential testing** applied to hardware design.

### 19.5.2. The Integrated Logic Analyzer

Simulation does not reveal every problem: interaction with real peripherals, timing violations, and differences between the simulation models and the real chips appear only on the board. Then we need to observe signals inside the chip, and signals inside an FPGA cannot be probed with an oscilloscope.

**Definition 19.5.1 (Integrated Logic Analyzer)** A debugging tool that is inserted into an FPGA design as an IP core, captures several internal signals in real time into on-chip block RAM when a trigger condition is met, and sends them back to the host over JTAG to be displayed as waveforms is called an **integrated logic analyzer** (ILA).

The steps for using an ILA are:

1. Instantiate the ILA core in the design and set the number of probes, the width of each, and the sample depth;
2. Connect its clock to the clock of the signals to be observed (usually the system clock), and connect the signals to be observed to the probes;
3. Synthesize and implement again, generate the bitstream, and download it to the FPGA;
4. In the Vivado hardware manager, connect to the ILA, set a trigger condition (such as "PC equals some address" or "the serial data register is written"), wait for the trigger, and read back the waveform for several cycles before and after it.

The sample depth of an ILA is limited by the block RAM capacity and is typically only a few thousand cycles, so the trigger condition must be chosen carefully; every change of the signals to be observed requires a new implementation run, which takes a long time. It is a tool at a different level from the software debugging supported by `ebreak` in [4.10.10](/4.10.10): one observes hardware signals, the other observes program state.

### 19.5.3. Common Coding Problems

| Problem | Symptom | Cause and fix |
|---|---|---|
| Multiple drivers | Synthesis gives a critical warning about a multi-driven net; X appears in simulation | The same `logic` is assigned in several `always` blocks. A signal may be assigned in only one `always_ff` or `always_comb` block ([4.9.9](/4.9.9#sec-9.7.4)) |
| Unintended latch | Synthesis warns "inferring latch"; behavior differs from simulation | Some branches of combinational logic do not assign the output. Use `always_comb` and give defaults for all outputs at the start of the block ([4.9.9](/4.9.9#sec-9.7.3)) |
| Clock-domain crossing | Sporadic errors that cannot be reproduced in simulation | A signal from another clock domain or from off chip (such as RxD) changes within the setup window, and the flip-flop enters **metastability**. Pass a single control signal through a two-stage **synchronizer**, and multi-bit data through a handshake or an asynchronous FIFO ([4.9.9](/4.9.9#sec-9.10.1)) |
| Timing violation | Simulation is correct, but results on the board are random | The delay of the critical path exceeds the clock period. Check the post-implementation timing report (a negative WNS is a violation), shorten the critical path, or lower the clock frequency |

When behavior on the board disagrees with simulation, first confirm that synthesis and implementation have no critical warnings, that the timing report shows no violations, and that every register has a reset; then observe with the ILA.

## 19.6. Performance Measurement and Further Directions

### 19.6.1. Performance Measurement

The monitor has a built-in set of test programs (loops, memory access, multiplication, and so on), run with the G command, with the running time recorded by the terminal. If the number of instructions $N$ the program executes and the clock frequency $f$ are known, the running time $T$ gives

$$
\mathrm{CPI} = \frac{T f}{N}.
$$
For example, a test program executes $5 \times 10^7$ instructions and runs for $6.5\,\mathrm{s}$ on a $50\,\mathrm{MHz}$ processor, so $\mathrm{CPI} = 6.5 \times 5 \times 10^7 / (5 \times 10^7) = 6.5$, close to the estimate of Example 19.3.1, which shows that the bottleneck is bus access. Once the counters `mcycle` and `minstret` are implemented, the cycle count and instruction count can be read directly before and after a program to obtain an accurate CPI ([4.10.10](/4.10.10#sec-10.4.2)). Comparing the CPI and clock frequency before and after each improvement (forwarding, branch prediction, cache) is a practical application of the performance equation in [4.10.1](/4.10.1): raising the frequency requires shortening the critical path, lowering the CPI requires reducing stalls, and the two often constrain each other.

### 19.6.2. Running an Operating System

Starting from the page-table version, implementing S mode, exception delegation ([4.10.10](/4.10.10#sec-10.8)), and more complete CSRs lets the processor run a small teaching operating system (such as uCore) and then a general-purpose operating system such as Linux. At that point, the boundary between the processor, the monitor, and the operating system is the hardware–OS interface discussed in [4.11](/4.11): privilege levels, traps, page tables, and interrupts.

### 19.6.3. Accelerators

A modern SoC is more than a CPU: a phone chip also has a GPU and an NPU, which are far more efficient than the CPU for graphics and artificial intelligence workloads ([4.10.20](/4.10.20)). The idea for integrating an NPU into the lab computer is to make it a device on the bus:

- Slave interface: the CPU configures the NPU through memory-mapped registers (matrix addresses, sizes, a start command) and polls it or waits for it to finish;
- Master interface: the NPU itself acts as a Wishbone master, reading matrices from SRAM and writing back results; this is **DMA** ([4.10.17](/4.10.17)), and the arbiter now has to serve three masters;
- On completion it raises an interrupt, or the CPU polls a status register.

**Example 19.6.1** Suppose the NPU performs 64 8-bit integer multiply-accumulates per cycle at $50\,\mathrm{MHz}$; it accesses SRAM over the 32-bit Wishbone bus and transfers one word every 2 cycles on average, that is, $100\,\mathrm{MB/s}$. Compute the product of two $64 \times 64$ matrices of 8-bit elements (the result is 32-bit integers):

- Computation: $64^3 = 262\,144$ multiply-accumulates take $262\,144 / 64 = 4096$ cycles, that is, $82\,\mu\mathrm{s}$;
- Data: reading the two matrices ($2 \times 4\,\mathrm{KiB}$) and writing back the result ($16\,\mathrm{KiB}$) comes to $24\,576\,\mathrm{B}$ and takes $246\,\mu\mathrm{s}$.

The data transfer takes 3 times as long as the computation, so performance is limited by **bandwidth** rather than by compute: each byte transferred supports only $2 \times 64^3 / 24\,576 \approx 21$ operations, whereas the NPU's compute per byte of bandwidth is $6.4 \times 10^9 / 10^8 = 64$ operations. The directions for improvement are to increase the reuse of each byte of data (for an $n \times n$ matrix product the number of operations per byte is about $n/3$, and larger tiles reuse more), to keep the results at 8 bits, to use burst transfers to widen the effective bandwidth, and to overlap data transfer with computation (double buffering). This kind of "which is the bottleneck, compute or bandwidth" analysis is treated in [4.10.20](/4.10.20).

:::

## Summary

- The lab computer = an SoC in the FPGA + two off-chip 4 MiB SRAMs + a serial port. Address space: from `0x8000_0000`, BaseRAM (monitor and user code) and ExtRAM (user data and monitor data); at `0x1000_0000`, a serial port with the 16550 layout; the timer uses the CLINT addresses (§19.1.2).
- The monitor offers the commands R, D, A, U, and G over the serial port. The basic version needs only 19 instructions, the interrupt and exception version adds CSRs and privilege levels, and the page-table version adds Sv32; QEMU serves as a reference (§19.1.3).
- Structure of the SoC: two Wishbone masters (IF and MEM) → arbiter (once granted, a master keeps the bus until it deasserts CYC) → address decoding and multiplexing → SRAM, serial, and timer slaves (§19.2.1).
- The master state machine IDLE → ACTION → DONE: DONE remembers that the access has completed, so that a frozen pipeline does not repeat accesses to device registers with side effects; byte accesses are handled with SEL and shifts for the byte lanes (§19.2.2).
- Pipeline: while either master waits, freeze all pipeline registers (stall, no bubble); in the advancing cycle generate control signals in the priority order trap > branch flush > load-use stall (§19.3.2). Bus accesses push the CPI above 6, and an instruction cache is the most effective improvement (Example 19.3.1).
- Order of extensions: CSRs → precise exceptions (choose the commit point) → timer and serial interrupts → Sv32 and TLB → cache (device regions uncached, `fence.i`) → new instructions and branch prediction (§19.4).
- Debugging: simulation plus execution-trace comparison; on the board, the integrated logic analyzer; common problems are multiple drivers, unintended latches, clock-domain crossing, and timing violations (§19.5).
- Performance: $\mathrm{CPI} = Tf/N$; an NPU on the bus is often limited by bandwidth (Example 19.6.1).

## Questions

1. Suppose the master of the MEM stage returns to IDLE immediately after the access completes (there is no DONE state), while the IF stage is still waiting for an instruction and the pipeline stays frozen. What happens when `sb a0, 0(t0)` (`t0 = 0x1000_0000`) is executed? What about `lbu a0, 0(t0)`?

   **Answer** During the freeze the MEM stage still holds this `sb`, `req` is still 1, and after returning to IDLE the master issues the same write request again, until the pipeline advances; the serial controller transmits once for each write it receives (if the transmitter is idle), so the same character may be sent twice or more. When `lbu` reads the serial data register, each read takes away one received byte and clears the "data received" flag, so a repeated read either overwrites the byte read first with the result of the later read or returns invalid data, and a character is lost. For SRAM there is no visible effect, so such errors cannot be found by tests that access only memory.

2. In Example 19.3.1, if the bus access is shortened from 4 cycles to 2 cycles (for example, the slave gives ACK in the same cycle as the request, and the master also saves the idle cycle after DONE), what is the CPI without a cache? How does it compare with adding only an instruction cache?

   **Answer** $\mathrm{CPI} \approx 1.29 \times 2 + 0.35 \times 2 = 3.28$, twice as fast as the original 6.56 but still worse than 2.69 with an instruction cache, which moves the dominant part, instruction fetch ($1.29$ per instruction), almost entirely off the bus. The two improvements can be combined: with a 2-cycle bus and an instruction cache, $\mathrm{CPI} \approx 1.29 + 0.7 = 1.99$.

3. The processor commits exceptions in the MEM stage. In some cycle the `lw` in the MEM stage takes a load access fault while the `jal` in the EX stage is resolved as taken. How does the controller of §19.3.2 handle it? If the EX stage instead holds a `csrrw` that writes `mtvec`, and the CSR is written in the EX stage, what goes wrong?

   **Answer** In the controller `trap` has higher priority than `ex_redirect`: the PC is set to `mtvec` rather than the target of the `jal`, all four pipeline registers become bubbles, the `lw` and the instructions after it, such as the `jal`, are voided, and `mepc` is the address of the `lw`; after the return the `lw` is re-executed and then the `jal`, so the result is precise. The `rd` of the `jal` is not written until the WB stage, and its PC redirection affects only which instruction is fetched, so both can be undone by the flush. If the `csrrw` wrote `mtvec` in the EX stage, the change would take effect at the same clock edge, yet it comes after the faulting `lw`: after the exception is taken it is voided, but `mtvec` has already changed (the trap may even go to the new entry), and after the return it executes once more, which violates the requirement of precise exceptions ([4.10.10](/4.10.10#sec-10.3.2)). The fix is to perform CSR writes at the commit point (the MEM stage), or to inhibit the CSR write of the EX stage when the MEM stage has an exception; likewise, accesses to device registers must not be issued before the exception checks of the earlier instructions.

4. After implementing the instruction cache, in the monitor we use the A command to write a program at `0x8010_0000` and run it with G; the first run is correct. After changing one instruction and running again, the result is the same as before the change. Why? How can it be fixed?

   **Answer** On the first run the program was read into the instruction cache; the modification made by the A command was written through the data path into SRAM (or the data cache), while the instruction cache still holds the old instruction, so the second run hits and executes the old code. The fix is to execute `fence.i` before the G command jumps to the user program; when the processor implements `fence.i`, it writes back the dirty blocks of the data cache and invalidates the whole instruction cache (or at least the relevant lines), then fetches again starting from the instruction after `fence.i`.

5. In Example 19.6.1, if the matrices are enlarged to $256 \times 256$ (still computed by the NPU in one pass, assuming its internal storage is sufficient), how long do the computation and the data transfer each take? Has the bottleneck changed?

   **Answer** The computation takes $256^3 / 64 = 262\,144$ cycles, that is, $5.24\,\mathrm{ms}$; the data are $2 \times 64\,\mathrm{KiB} + 256\,\mathrm{KiB} = 393\,216\,\mathrm{B}$, which take $3.93\,\mathrm{ms}$. The computation time now exceeds the transfer time, so the bottleneck moves from bandwidth to compute: the number of operations per byte is $2 \times 256^3 / 393\,216 \approx 85$, above the balance point of 64. This shows that the larger the matrices and the more the data are reused, the better an accelerator can exploit its compute; in practice an NPU has limited on-chip storage and must use tiling ([4.10.13](/4.10.13#sec-13.6.2)) to trade off reuse against on-chip capacity.
