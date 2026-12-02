---
title: Exceptions and Interrupts
description: "Concepts, classification, and the general response sequence of exceptions and interrupts; exception handling in the multicycle processor and in the pipeline, precise exceptions, and ordering of simultaneous exceptions; the RISC-V privileged architecture: privilege levels, harts, control and status registers and their instructions; trap entry and return in M-mode (mtvec, mepc, mcause, mtval, mstatus, mie/mip); timer interrupts and wfi; U-mode and physical memory protection; S-mode and trap delegation; interrupt sources and interrupt controllers (ACLINT, PLIC, AIA)."
source_hash: de3c2fcbb20d
---

So far the processor has changed the order of execution only as the program itself intends: sequential execution, branches, jumps. But a running program always meets events that it did not anticipate and cannot express in its instructions: an instruction it does not recognize, an address that does not exist, a request from a user program for an operating system service, an expired timer, data arriving from a device. The mechanism for handling such events is **exceptions** and **interrupts**: when the hardware detects an event, it suspends the current program, saves enough state to resume it, jumps to a handler prepared in advance, and returns once the handler finishes. This is the hardware foundation of the operating system, which relies on it to switch between user programs and the kernel ([4.11.1](/4.11.1)), to time-share the processor with timer interrupts ([4.11.2](/4.11.2)), and to implement virtual memory with page faults ([4.11.4](/4.11.4)). This chapter discusses the mechanism from the hardware side: we first present the general concepts and the response sequence, then show how it is implemented in the **multicycle processor** ([4.10.7](/4.10.7)) and in the **pipeline** ([4.10.8](/4.10.8), [4.10.9](/4.10.9)), and finally use the RISC-V privileged architecture as an example to cover privilege levels, control and status registers, trap entry and return, timer interrupts, protection, and trap delegation in full. The specification followed is the privileged specification ratified by RISC-V International in 2025; how I/O devices cooperate with the processor through interrupts is discussed in [4.10.17](/4.10.17).

## 10.1. Concepts of Exceptions and Interrupts

### 10.1.1. Exceptions and Interrupts

Events that interrupt the normal flow of a program have two sources. One lies inside the processor and is caused by the instruction being executed: a misaligned or inaccessible address at instruction fetch, an illegal opcode found at decode, a misaligned, inaccessible, or non-resident address at a memory access, and a system call instruction that the program executes on purpose. The other lies outside the processor: an I/O device requests service, a timer expires, another processor core sends a notification. Following the convention of [4.11.1](/4.11.1), both kinds are called **exceptions**, and the external kind is called an **interrupt**. The two differ essentially in their timing relation to the program:

| | Synchronous exception (exception in the narrow sense) | Interrupt |
|---|---|---|
| Relation to the current instruction | Caused by a particular instruction; causally related | Unrelated to the current instruction |
| Where it occurs | Deterministic: always at the same instruction under the same conditions | Nondeterministic: depends on when the external event arrives |
| Re-execution | Occurs again if the condition persists | Does not recur because of re-execution |
| Examples | illegal instruction, memory access fault, page fault, `ecall`, `ebreak` | timer, device, inter-processor interrupt |

Terminology is not uniform. Intel calls both kinds interrupts, and many textbooks use "interrupt" for all of them; RISC-V uses **trap** for the transfer of control to a handler, "exception" for the synchronous causes, and "interrupt" for the asynchronous causes. By where execution resumes after handling, synchronous exceptions are further divided into **traps** (intentional, such as system calls, which return to the next instruction), **faults** (potentially correctable errors such as a **page fault**, after which the faulting instruction is re-executed), and **aborts** (unrecoverable errors); see [4.11.1](/4.11.1#sec-1.3.2).

Note that RISC-V deliberately reduces the variety of exceptions: integer division by zero raises no exception (`div` returns all ones and `rem` returns the dividend, [4.10.5](/4.10.5)), and integer overflow on addition raises none either; when needed, software detects it with comparisons and branches. Exceptions are reserved for situations that truly require the operating system, which keeps the places in the pipeline that can raise exceptions few and concentrated.

### 10.1.2. The General Response and Handling Sequence

Neither the time nor the place of an exception is known in advance, so the program cannot check for it after every instruction. The mechanism is therefore "transparent" to the interrupted program: once the hardware detects an event, it enters the handler automatically and returns afterward, and the interrupted program does not know that anything happened (unless the handler deliberately changes its state, as with the return value of a system call). The whole process is divided between hardware and software:

| Phase | Done by | Work |
|---|---|---|
| Detection | hardware | detect exceptions in each stage of instruction execution; between instructions, check for pending and enabled interrupts |
| Response | hardware, in one step | disable interrupts; save the resume point (the address of the faulting instruction, or the return address), the cause, and necessary state; switch to a higher privilege level; determine the handler entry from the cause and jump to it |
| Handling | software (the **exception handler**) | save the registers it will use; read the cause register and dispatch by type; enable interrupts if nesting is allowed; do the work; restore the registers |
| Return | hardware, triggered by a special return instruction | restore the resume point into the PC, and restore the interrupt-enable state and privilege level |

Interrupts are disabled during the response phase because saving the context must not itself be interrupted by a new interrupt: the new one would overwrite the resume point and cause that have not yet been saved. There are two ways to determine the handler entry.

**Definition 10.1.1 (Vectored Interrupt)** The scheme in which the entry address of the handler is determined directly by the cause of the exception or interrupt (usually a base address plus an offset proportional to the cause number) is called a **vectored interrupt**; the scheme in which all causes share one entry and the handler reads the cause register and dispatches in software is called the single-entry (polled) scheme.

The vectored scheme saves a few dispatch instructions in software, which matters for embedded systems with strict interrupt latency requirements; the interrupt descriptor table of x86 is an **exception table**. RISC-V supports both schemes (§10.5.1): synchronous exceptions always enter the same entry, and interrupts may optionally be vectored by cause.

## 10.2. Exception Handling in the Multicycle Processor

Adding exception handling to the [multicycle processor](/4.10.7) requires two more registers in the datapath and more states in the **finite-state machine** of the controller:

- an exception PC register (`mepc` in RISC-V), which holds the address of the instruction that caused the exception. The multicycle processor has already updated the PC to PC $+ 4$ in the fetch state, so what must be saved is the old PC latched together with the instruction, not the current PC;
- a cause register (`mcause`), which holds the cause of the exception, such as a bad instruction address, an illegal opcode, a bad data address, or the number of an external interrupt request;
- one more input to the PC multiplexer: the handler entry address (from `mtvec`).

The controller changes in two places. First, transitions are added to the states that detect exceptions. For example, when the decode state finds that the opcode belongs to no implemented instruction, it no longer goes to an execute state but to a new "illegal instruction exception" state; in this state it writes `mepc` (EPCWrite), writes `mcause` (CauseWrite), selects the entry address and writes it into the PC (PCWrite), and returns to the fetch state, so the next instruction fetched is the first instruction of the handler. Second, an interrupt is unrelated to any instruction and can be checked uniformly after one instruction ends and before the next begins: a test is added where the controller returns to the fetch state, and if an interrupt is pending and enabled, the controller first enters a "take interrupt" state, in which `mepc` holds the address of the next instruction to execute.

```mermaid
stateDiagram-v2
  [*] --> Fetch
  Fetch --> Decode
  Decode --> Execute: valid opcode
  Decode --> IllegalInstr: illegal opcode
  Decode --> Ecall: ecall / ebreak
  Execute --> MemAccess: lw / sw
  MemAccess --> AccessFault: misaligned or inaccessible address
  Execute --> CheckInt
  MemAccess --> CheckInt
  CheckInt --> Fetch: no pending interrupt
  CheckInt --> TakeInt: pending and enabled interrupt
  IllegalInstr --> Fetch: write mepc, mcause, PC ← mtvec
  Ecall --> Fetch: write mepc, mcause, PC ← mtvec
  AccessFault --> Fetch: write mepc, mcause, mtval, PC ← mtvec
  TakeInt --> Fetch: mepc ← next instruction, PC ← mtvec
```

The figure merges the execute and write-back states into two schematic states, Execute and MemAccess; CheckInt need not be a separate state and can be folded into the next-state logic of the last state. Note that the instruction that raises an exception must not have modified the processor state (written a register or memory) before entering the exception state; otherwise the handler cannot make it execute again. In the multicycle processor this is easy to guarantee, because each instruction writes the register file or memory only in its last state, and every exception is detected before that.

## 10.3. Exceptions in the Pipeline

### 10.3.1. An Exception Is a Control Hazard

In the **instruction pipeline**, five instructions are in different stages at the same time, and an exception can be detected in any stage:

| Stage | Exceptions that may be detected |
|---|---|
| IF | misaligned instruction address, instruction fetch access fault, instruction page fault |
| ID | illegal instruction; `ecall`, `ebreak`; access to a CSR or privileged instruction without permission |
| EX | misaligned memory address (the address is computed in this stage) |
| MEM | data access fault, data page fault |
| any time | interrupt (unrelated to any instruction) |

Handling an exception resembles handling a mispredicted branch: instructions that entered the pipeline after the faulting instruction must be discarded, the PC is changed to the handler entry, and fetching restarts from there. An exception is therefore regarded as a **control hazard**, and the same **flush** mechanism is used to discard instructions: the control signals in the **pipeline registers** are cleared so that these instructions become **bubbles** and no longer write the register file or memory ([4.10.9](/4.10.9)). Unlike a branch, the faulting instruction itself usually also has to be discarded: it must not write back its result, because the handler may need to execute it again (page fault) or may need to see the register values from before its execution.

### 10.3.2. Precise Exceptions

**Definition 10.3.1 (Precise Exception)** An exception is a **precise exception** if, when the processor responds to it, all instructions before the faulting instruction have completed, neither the faulting instruction nor any later instruction has changed the architectural state of the processor (registers, memory, CSRs), and the exception PC register holds exactly the address of the faulting instruction (for an interrupt, the address of the first instruction not yet executed). An exception that does not satisfy this condition is called an **imprecise exception**: the exception PC holds only the current PC or an approximation of it, some later instructions may already have completed, and the operating system must infer and clean up the situation.

Precise exceptions make the operating system's job simple: the state the handler sees is as if the program had stopped just before the faulting instruction, so after the cause is repaired it only needs to re-execute from `mepc`; the whole mechanism of the **page fault** and **virtual memory** depends on this. The price is hardware complexity: exceptions detected at different times in different stages of the pipeline must be handled in program order. RISC-V requires all exceptions to be precise. Some early high-performance machines (such as the floating-point unit of the IBM 360/91) provided only imprecise exceptions; modern processors with **out-of-order execution** also provide precise exceptions, at the cost of a structure that commits instructions in program order (the **reorder buffer**).

In an in-order five-stage pipeline, the general method for implementing precise exceptions is:

1. When any stage detects an exception, it does not respond immediately but records the cause, the instruction address, and extra information (such as the faulting address) in the pipeline registers and lets the record travel with the instruction; this instruction and the ones after it produce no more side effects (no register file write, memory write, or CSR write) and are treated as bubbles in later stages;
2. One stage of the pipeline is chosen as the commit point (for example MEM or just before WB): only when an instruction carrying an exception record reaches the commit point are `mepc`, `mcause`, and `mtval` written, the entire pipeline flushed, and the PC changed to the handler entry;
3. Instructions beyond the commit point (the earlier ones) complete as usual.

Because instructions reach the commit point in program order, the first exception to reach it belongs to the earliest instruction in program order; later instructions that detected their exceptions earlier are discarded along with the flush. In the design, take care that nothing irrevocable happens before the commit point: a `sw` writing memory and a CSR instruction writing a CSR must wait until it is certain that no earlier instruction has an exception. For example, if exceptions are handled in the EX stage, the memory access in the MEM stage might still cause a page fault, so the page table must be consulted early in EX; if exceptions are handled in the MEM stage, branch jumps and CSR writes in EX take effect only after MEM confirms that there is no exception.

### 10.3.3. Simultaneous Exceptions

Several instructions may detect exceptions in the same clock cycle, and one instruction may meet the conditions of several exceptions at once. The former are handled in program order, earliest instruction first, which is exactly what precise exceptions require; for the latter, a fixed priority given by the specification selects the one written into `mcause`. The priority of synchronous exceptions in RISC-V (from high to low) is roughly: instruction address breakpoint; instruction page fault or access fault; illegal instruction; misaligned instruction address; `ecall`, `ebreak`; data address breakpoint; data page fault or access fault, with misalignment ranked before or after them (implementation-defined).

**Example 10.3.1** A five-stage pipeline executes the following instructions, with exceptions committed in the MEM stage:

```asm
0x40:  sub  x11, x2, x4
0x44:  and  x12, x2, x5
0x48:  lw   x13, 0(x6)       # x6 holds an address with no memory behind it
0x4C:  add  x1, x2, x1
0x50:  .word 0xFFFFFFFF      # not a valid instruction
```

When `lw` enters the MEM stage in cycle 6, an access fault is detected; in the same cycle, the word at address `0x50` is recognized as an illegal instruction in the ID stage. Both exceptions are detected at the same time, but `lw` is earlier in the program, so the exception of `lw` is the one taken:

| Instruction | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| `sub` | IF | ID | EX | MEM | WB | | | |
| `and` | | IF | ID | EX | MEM | WB | | |
| `lw` | | | IF | ID | EX | MEM (access fault) | discarded | |
| `add` | | | | IF | ID | EX | discarded | |
| illegal instruction | | | | | IF | ID (illegal instruction) | discarded | |
| `0x54` | | | | | | IF | discarded | |
| 1st handler instruction | | | | | | | IF | ID |

At the end of cycle 6, `mepc` $\gets$ `0x48`, `mcause` $\gets 5$ (load access fault), and `mtval` $\gets$ the address in `x6`; `sub` and `and` complete normally, `lw` does not write `x13`, the three instructions after it are discarded, and the exception record of the illegal instruction is dropped with them. If the handler repairs the cause and returns to `0x48`, the illegal-instruction exception is detected and taken when the program reaches `0x50`.
:::

### 10.3.4. Where to Insert an Interrupt

An interrupt belongs to no instruction, so the implementation has some freedom: as long as a boundary is chosen such that all instructions before it complete and all after it are discarded, with `mepc` pointing to the first instruction after the boundary, the result is precise. Two approaches are common:

- In the IF or ID stage, check whether an interrupt is pending and enabled; if so, mark the current instruction with an "interrupt" tag and let it flow to the commit point like an exception before responding; `mepc` is then the address of this instruction, which is itself discarded and executed again after the return;
- Wait until the instructions already in the pipeline have completed before responding (draining); the interrupt latency is somewhat longer, but no instruction needs to be discarded.

With the first approach, if an instruction ahead of the tagged one has an exception before the tagged one reaches the commit point, that exception is taken first and the interrupt tag is dropped by the flush; because the interrupt request is still asserted, it is found again at the next check and is not lost.

## 10.4. The RISC-V Privileged Architecture

### 10.4.1. Privilege Levels

**Definition 10.4.1 (Privilege Level)** The level of authority at which a processor runs at any moment is called its **privilege level**, also called the privilege mode. Each privilege level can execute different instructions and access different CSRs and memory; a higher privilege level can use all the functions of the lower ones, but not conversely.

RISC-V defines three privilege levels; their encodings are stored in fields such as MPP of `mstatus`:

| Encoding | Name | Abbreviation | Use |
|---|---|---|---|
| `00` | user | U | applications |
| `01` | supervisor | S | operating system kernel; supports paged **virtual memory** |
| `10` | reserved | | the hypervisor extension H does not use this encoding; it adds a "virtualization" bit above S and U to obtain VS and VU modes |
| `11` | machine | M | firmware; intercepts and handles all exceptions; accesses hardware directly |

M-mode is the only privilege level that must be implemented, and the processor is in M-mode after reset. Three combinations are implemented as needed: M only (simple embedded systems); M and U (embedded systems that need protection); M, S, and U (running general-purpose operating systems such as Linux). The processor runs at a low privilege level most of the time, and on an exception or interrupt hands control to a higher level. The U and S here are the **user mode** and **kernel mode** of [4.11.1](/4.11.1); M-mode lies below the kernel and runs firmware that implements the SBI (supervisor binary interface), such as OpenSBI, providing the kernel with a few services such as timers and inter-processor interrupts.

**Definition 10.4.2 (Hardware Thread)** A hardware execution context with its own registers, PC, and CSRs, able to fetch and execute instructions independently, is called a **hart** (short for hardware thread).

A hart is the counterpart of a software thread: it is the execution environment provided by hardware, and the operating system schedules software threads onto harts. Most processor cores have only one hart; a core that supports simultaneous multithreading provides each hart with its own registers and CSRs while sharing the same functional units. The number of each hart can be read from the read-only CSR `mhartid`, and the boot code of a multicore system uses it to decide which hart does the initialization while the others wait. Privilege levels, traps, and CSRs are all defined per hart.

### 10.4.2. Control and Status Registers

RISC-V has very few privileged instructions: most of the functionality of the privileged architecture is provided by reading and writing a set of dedicated registers.

**Definition 10.4.3 (Control and Status Register)** A register in the processor that holds running state, configuration, or counter values and can be accessed only by the dedicated CSR instructions is called a **control and status register**. RISC-V CSRs have their own 12-bit address space, up to 4096 registers, independent of the addresses of the general-purpose **register file** and of memory.

The top four bits of the 12-bit address encode access permissions by convention, so the hardware needs to check only these bits to decide whether an access is legal:

| Address bits | Meaning |
|---|---|
| `csr[11:10]` | `00`, `01`, `10`: read/write; `11`: read-only |
| `csr[9:8]` | lowest privilege level that can access it: `00` U, `01` S, `10` HS of the hypervisor extension, `11` M |

Accessing a nonexistent CSR, accessing a CSR at an insufficient privilege level, or writing a read-only CSR raises an illegal instruction exception. The addresses of a few commonly used CSRs confirm this convention:

| CSR | Address | `[11:10]` | `[9:8]` | Description |
|---|---|---|---|---|
| `cycle` | `0xC00` | `11` read-only | `00` U | clock cycle count ([4.10.3](/4.10.3)) |
| `time` | `0xC01` | `11` read-only | `00` U | read-only copy of the real-time clock `mtime` |
| `instret` | `0xC02` | `11` read-only | `00` U | number of retired instructions |
| `sstatus` | `0x100` | `00` read/write | `01` S | S-mode status |
| `satp` | `0x180` | `00` read/write | `01` S | address translation and protection ([4.10.14](/4.10.14)) |
| `mstatus` | `0x300` | `00` read/write | `11` M | M-mode status |
| `mepc` | `0x341` | `00` read/write | `11` M | M-mode exception PC |
| `mhartid` | `0xF14` | `11` read-only | `11` M | hart number |

The only CSRs U-mode can read are counters such as `cycle`, `time`, and `instret`, and M-mode can forbid lower levels from reading them through `mcounteren`. The CSR address space is sparse: an implementation provides only the CSRs it supports, and accesses to all other addresses are treated as illegal instructions.

### 10.4.3. CSR Instructions

CSR instructions belong to the Zicsr extension. They all use the I-type format with the SYSTEM opcode (`1110011`), and the 12-bit immediate field holds the CSR address. So that "read the old value, write the new value" cannot be interrupted by other events, every CSR instruction is an **atomic operation** that combines read and write:

| Instruction | funct3 | Operation ($t$ is the old CSR value) |
|---|---|---|
| `csrrw rd, csr, rs1` | `001` | $R[\mathrm{rd}] \gets t$, CSR $\gets R[\mathrm{rs1}]$ |
| `csrrs rd, csr, rs1` | `010` | $R[\mathrm{rd}] \gets t$, CSR $\gets t \lor R[\mathrm{rs1}]$ (set bits) |
| `csrrc rd, csr, rs1` | `011` | $R[\mathrm{rd}] \gets t$, CSR $\gets t \land \lnot R[\mathrm{rs1}]$ (clear bits) |
| `csrrwi rd, csr, uimm` | `101` | same as `csrrw`, with the 5-bit unsigned immediate in the rs1 field as the source operand |
| `csrrsi rd, csr, uimm` | `110` | same as `csrrs`, using the immediate |
| `csrrci rd, csr, uimm` | `111` | same as `csrrc`, using the immediate |

Reading or writing some CSRs has side effects of its own, so the specification stipulates that `csrrw` does not read the CSR when rd is `x0`, and `csrrs` and `csrrc` do not write the CSR when rs1 is `x0` (or uimm is 0 in the immediate forms); thus merely reading a read-only CSR raises no exception. The commonly used **pseudoinstructions** are built on these rules:

| Pseudoinstruction | Expands to | Effect |
|---|---|---|
| `csrr rd, csr` | `csrrs rd, csr, x0` | read only |
| `csrw csr, rs` | `csrrw x0, csr, rs` | write only |
| `csrs csr, rs` / `csrc csr, rs` | `csrrs x0, csr, rs` / `csrrc x0, csr, rs` | set / clear bits |
| `csrwi`, `csrsi`, `csrci` | the corresponding immediate forms | e.g. `csrsi mstatus, 8` sets the MIE bit (enables interrupts) |
| `rdcycle rd`, `rdtime rd`, `rdinstret rd` | `csrrs rd, cycle, x0`, etc. | read a counter |

When implementing CSR instructions in a pipeline, the simplest approach is to do the CSR read and write in the same stage, avoiding **read after write** conflicts between CSRs. In the MEM stage, the value read from a CSR, like that of a load instruction, is available only at the end of MEM, so a later instruction that uses it must stall as in a load-use hazard; in the EX stage, the CSR is modified in EX, and if an earlier instruction is then found to have an exception, the modification must be undone, or the CSR write must wait until it is certain that there is no exception (§10.3.2).

### 10.4.4. Privileged Instructions

Besides the CSR instructions, only the following instructions are related to the privileged architecture; all use the SYSTEM opcode:

| Instruction | Encoding | Effect | Privilege levels that may execute it |
|---|---|---|---|
| `ecall` | `0x00000073` | environment call: raises a synchronous exception to request service from a higher privilege level (in U-mode this is a **system call**, in S-mode a call to the SBI firmware) | all |
| `ebreak` | `0x00100073` | breakpoint: raises a breakpoint exception, for use by a **debugger** | all |
| `mret` | `0x30200073` | return from a trap taken in M-mode (§10.5.4) | M |
| `sret` | `0x10200073` | return from a trap taken in S-mode (§10.8) | S and above |
| `wfi` | `0x10500073` | wait for interrupt (§10.6.3) | M, S; optional in U-mode |
| `sfence.vma rs1, rs2` | funct7 = `0001001` | virtual memory fence: invalidates address translations cached in the **translation lookaside buffer** ([4.10.14](/4.10.14)) | S and above |

Strictly speaking, `ecall` and `ebreak` are not **privileged instructions**: any privilege level can execute them, and their purpose is precisely to enter a higher level from a lower one. The others, when executed at an insufficient privilege level, raise an illegal instruction exception; RISC-V does not distinguish a "privileged instruction exception" from an "illegal instruction exception", which both simplifies the hardware and avoids exposing to lower-level software which privileged instructions the implementation supports.

## 10.5. Trap Entry and Return in M-mode

### 10.5.1. CSRs Used by Traps

Handling traps in M-mode requires the following CSRs:

| CSR | Address | Role |
|---|---|---|
| `mtvec` (trap-vector base address) | `0x305` | handler entry: base address BASE and mode MODE |
| `mepc` (exception PC) | `0x341` | for a synchronous exception, the faulting instruction; for an interrupt, the instruction to execute after the return |
| `mcause` (cause) | `0x342` | top bit 1 means interrupt, 0 means synchronous exception; the remaining bits are the exception code |
| `mtval` (trap value) | `0x343` | extra information: the faulting address for address-related exceptions, the instruction encoding for illegal instruction exceptions (optional), otherwise 0 |
| `mscratch` | `0x340` | lets the handler keep one word, usually the address of the M-mode stack or a context area |
| `mstatus` | `0x300` | global interrupt-enable bits and the state from "before the trap" |
| `mie` / `mip` (interrupt enable / pending) | `0x304` / `0x344` | enable bits / pending bits of each class of interrupt |

The two lowest bits of `mtvec` are MODE and the others are BASE (4-byte aligned). With MODE = 0 (direct), every trap sets the PC to BASE; with MODE = 1 (vectored), synchronous exceptions still enter BASE, while interrupts enter BASE $+ 4 \times$ exception code, which is the vectored interrupt. For example, `mtvec` $=$ `0x80000101` denotes vectored mode with BASE $=$ `0x80000100`, and the entry of the M-mode timer interrupt (exception code 7) is `0x80000100` $+ 28 =$ `0x8000011C`; each entry is a single word, usually holding a `j` instruction that jumps to the real handler.

Exception codes of `mcause` (privileged specification, 2025 edition, reserved encodings omitted):

| Interrupt bit | Code | Cause | Interrupt bit | Code | Cause |
|---|---|---|---|---|---|
| 1 | 1 | S-mode software interrupt | 0 | 0 | instruction address misaligned |
| 1 | 3 | M-mode software interrupt | 0 | 1 | instruction access fault |
| 1 | 5 | S-mode timer interrupt | 0 | 2 | illegal instruction |
| 1 | 7 | M-mode timer interrupt | 0 | 3 | breakpoint |
| 1 | 9 | S-mode external interrupt | 0 | 4 / 6 | load / store (including AMO) address misaligned |
| 1 | 11 | M-mode external interrupt | 0 | 5 / 7 | load / store access fault |
| 1 | 13 | counter-overflow interrupt | 0 | 8 / 9 / 11 | `ecall` from U / S / M-mode |
| 1 | $\ge 16$ | reserved for platform use | 0 | 12 / 13 / 15 | instruction / load / store page fault |
| | | | 0 | 16, 18, 19 | double trap, software check, hardware error |

The interrupt encodings follow a pattern: exception code $= 4k + m$, where $k = 0, 1, 2$ are software, timer, and external interrupts, and $m$ is the encoding of the target privilege level (1 for S, 3 for M). An access fault means that the physical address is inaccessible (nonexistent, or forbidden by PMP, §10.7), whereas a page fault comes from paged address translation ([4.10.14](/4.10.14)); load and load-reserved instructions raise load-type exceptions, and store, store-conditional, and AMO instructions raise store-type exceptions. Because the interrupt bit is the top bit, the handler can tell an interrupt from a synchronous exception with a single `bltz` (or `bgez`).

The main fields of `mstatus` related to traps (bit positions for RV32):

| Bit | Field | Role |
|---|---|---|
| 1 / 3 | SIE / MIE | global interrupt enable for S / M-mode |
| 5 / 7 | SPIE / MPIE | value of SIE / MIE before the trap |
| 8 | SPP | privilege level before a trap into S-mode (1 bit: U or S) |
| 12:11 | MPP | privilege level before a trap into M-mode (2 bits) |
| 17 | MPRV | when 1, M-mode loads and stores do address translation and protection checks at the privilege level given by MPP |
| 18 / 19 | SUM / MXR | whether S-mode may access U-mode pages / whether executable pages may be read ([4.10.14](/4.10.14)) |
| 20 / 21 / 22 | TVM / TW / TSR | make S-mode accesses to `satp` and `sfence.vma`, `wfi`, and `sret` trap to M-mode (for virtualization and debugging) |

In a simple processor with only M-mode and without floating-point or vector extensions, the only effective fields are MIE and MPIE (MPP is fixed to M). The three groups of fields xIE, xPIE, and xPP form a two-level stack: on a trap the "current" value is pushed into the "previous" field, and on return it is popped, so that when trapping from a lower privilege level the hardware has saved all the state needed for the return.

`mie` and `mip` have the same layout, and bit $i$ corresponds to the interrupt with exception code $i$: bits 3, 7, 11 are the M-mode software, timer, and external interrupts (MSIE/MSIP, MTIE/MTIP, MEIE/MEIP), bits 1, 5, 9 are the three S-mode ones, and bit 13 is the counter-overflow interrupt. The M-level pending bits are read-only and are set and cleared by the interrupt sources: MTIP is cleared by writing `mtimecmp`, MSIP is controlled by a memory-mapped register, and MEIP is driven by the external interrupt controller (§10.9). An interrupt $i$ can enter M-mode if

$$
\mathtt{mip}[i] \land \mathtt{mie}[i] \land \bigl(\text{current privilege level below M} \lor \mathtt{mstatus.MIE}\bigr),
$$

and it has not been delegated to S-mode (§10.8). That is, while running in U or S-mode, M-level interrupts are always globally enabled, and `mstatus.MIE` controls only whether M-mode itself can be interrupted. When several interrupts qualify at once, they are taken in the fixed priority order MEI, MSI, MTI, SEI, SSI, STI, LCOFI: interrupts of a higher privilege level precede those of a lower level (to support preemption), and external interrupts precede the internal software and timer interrupts (devices often require a short response time).

### 10.5.2. What the Hardware Does on a Trap

**Algorithm 10.5.1 (Trap into M-mode)** When a hart decides to respond to a trap into M-mode, the hardware performs the following in one indivisible step:

1. `mepc` $\gets$ the PC of the faulting instruction (synchronous exception), or the PC of the first instruction to execute after the return (interrupt);
2. `mcause` $\gets$ interrupt bit and exception code; `mtval` $\gets$ the faulting address, the instruction encoding, or 0;
3. `mstatus.MPIE` $\gets$ `mstatus.MIE`, `mstatus.MIE` $\gets 0$ (interrupts disabled);
4. `mstatus.MPP` $\gets$ the privilege level before the trap, and the current privilege level $\gets$ M;
5. PC $\gets$ the entry address determined by `mtvec`.

The processor then fetches from the entry and executes the software handler. Note that the hardware saves no general-purpose register: which ones to save and where is left entirely to software.

### 10.5.3. The Handler

The first thing a handler does is free a few registers to work with, but at this moment all general-purpose registers still belong to the interrupted program and must not be overwritten freely; `mscratch` exists for this purpose. A common convention is that while a U-mode program runs, `mscratch` holds the top of the M-mode stack, and the handler entry exchanges `sp` and `mscratch` with a single `csrrw`, so that `sp` points to the M-mode stack and the interrupted program's `sp` is stored in `mscratch`. The following steps are:

1. Save the general-purpose registers to be used onto the stack (or a context area), forming a trap frame, similar to the **stack frame** of a function call;
2. Read `mcause` to determine the type and branch to the specific handling function (external interrupt, timer interrupt, inter-processor interrupt, system call, various faults);
3. If nesting is supported (§10.6.2), save `mepc`, `mcause`, and so on before enabling interrupts; disable interrupts before returning;
4. Set the correct return address: for `ecall` and `ebreak`, `mepc` points to the instruction itself, so software must add 4 to `mepc`, otherwise the instruction would execute again after the return; for faults that must be re-executed (such as a page fault after repair), `mepc` stays unchanged; for interrupts, `mepc` is already the next instruction to execute and needs no change;
5. Restore the saved registers, exchange `sp` and `mscratch` again, and execute `mret`.

The following is a skeleton of an RV32 M-mode handler, assuming that all traps come from U-mode and that `mtvec` is in direct mode. It saves only the caller-saved registers (the callee-saved registers are the responsibility of the C function itself, see the **calling convention**) and leaves the real handling to the C function `handle_trap`, which returns the new `mepc`:

```asm
    .align 2
trap_entry:
    csrrw sp, mscratch, sp      # sp <- M-mode stack, mscratch <- user sp
    addi  sp, sp, -64
    sw    ra,  0(sp)
    sw    t0,  4(sp)
    sw    t1,  8(sp)
    sw    t2, 12(sp)
    sw    a0, 16(sp)
    sw    a1, 20(sp)
    sw    a2, 24(sp)
    sw    a3, 28(sp)
    sw    a4, 32(sp)
    sw    a5, 36(sp)
    sw    a6, 40(sp)
    sw    a7, 44(sp)
    sw    t3, 48(sp)
    sw    t4, 52(sp)
    sw    t5, 56(sp)
    sw    t6, 60(sp)
    mv    a0, sp                # a0 = pointer to the trap frame
    csrr  a1, mcause
    csrr  a2, mepc
    csrr  a3, mtval
    call  handle_trap           # returns the new mepc in a0
    csrw  mepc, a0
    lw    ra,  0(sp)
    lw    t0,  4(sp)
    lw    t1,  8(sp)
    lw    t2, 12(sp)
    lw    a0, 16(sp)
    lw    a1, 20(sp)
    lw    a2, 24(sp)
    lw    a3, 28(sp)
    lw    a4, 32(sp)
    lw    a5, 36(sp)
    lw    a6, 40(sp)
    lw    a7, 44(sp)
    lw    t3, 48(sp)
    lw    t4, 52(sp)
    lw    t5, 56(sp)
    lw    t6, 60(sp)
    addi  sp, sp, 64
    csrrw sp, mscratch, sp      # restore user sp, mscratch <- M-mode stack
    mret
```

```c
#include <stdint.h>

struct trap_frame { uint32_t ra, t0, t1, t2, a[8], t3, t4, t5, t6; };

uint32_t handle_trap(struct trap_frame *f, int32_t mcause, uint32_t mepc, uint32_t mtval) {
    if (mcause < 0) {                          /* interrupt: the top bit is set */
        switch (mcause & 0x7fffffff) {
        case 7:  handle_timer(); break;        /* machine timer interrupt */
        case 11: handle_external(); break;     /* machine external interrupt */
        }
        return mepc;                           /* resume where we were interrupted */
    }
    switch (mcause) {
    case 8:                                    /* ecall from U-mode */
        f->a[0] = do_syscall(f->a[7], f->a[0], f->a[1], f->a[2]);
        return mepc + 4;                       /* skip the ecall instruction */
    default:                                   /* illegal instruction, access fault, ... */
        kill_user_program(mcause, mtval);
        return user_restart_point();
    }
}
```

The system call number goes in `a7`, the arguments in `a0`–`a5`, and the return value is written back to `a0`, the same convention as Linux on RISC-V; the return value is written into the trap frame, so it lands in `a0` when the registers are restored. If the handler needs to switch the processor to another program (a **context switch**), it must save all 31 general-purpose registers and `mepc` and load those of the other program; this is what the process switch of [4.11.2](/4.11.2) looks like at the hardware level.

### 10.5.4. Return

**Algorithm 10.5.2 (mret)** When `mret` executes, let $y$ be the privilege level stored in `mstatus.MPP`; the hardware performs the following in one indivisible step:

1. `mstatus.MIE` $\gets$ `mstatus.MPIE`;
2. current privilege level $\gets y$;
3. `mstatus.MPIE` $\gets 1$;
4. `mstatus.MPP` $\gets$ the lowest privilege level supported by the implementation (U if U-mode is implemented, otherwise M); if $y \ne$ M, also set `mstatus.MPRV` $\gets 0$;
5. PC $\gets$ `mepc`.

Step 4 changes MPP to the lowest privilege level to expose software errors in managing this two-level stack: if a handler forgets to save MPP when nesting, the second `mret` goes back to U-mode instead of silently staying in M-mode. `mret` is also the only way from M-mode into a lower privilege level: to start a user program, M-mode software sets MPP to U and `mepc` to the program entry, and then executes `mret`.

The whole trap and return flow is as follows:

```mermaid
flowchart TB
  A["U-mode program runs"] --> B{"exception detected, or interrupt pending and enabled"}
  B -- "hardware, atomically" --> C["mepc, mcause, mtval ← resume point and cause<br/>MPIE ← MIE, MIE ← 0<br/>MPP ← U, privilege level ← M<br/>PC ← mtvec"]
  C --> D["software: swap sp and mscratch<br/>save registers"]
  D --> E["software: dispatch on mcause and handle<br/>modify mepc as needed"]
  E --> F["software: restore registers<br/>swap sp and mscratch"]
  F -- "mret" --> G["hardware, atomically:<br/>MIE ← MPIE, privilege level ← MPP<br/>MPIE ← 1, MPP ← U<br/>PC ← mepc"]
  G --> A
```

## 10.6. Timer Interrupts

### 10.6.1. mtime and mtimecmp

An operating system needs a timer to time-share the processor and to keep time. A RISC-V platform provides a 64-bit real-time counter `mtime` that increments at a constant frequency, and a 64-bit compare register `mtimecmp` for each hart; when `mtime` $\ge$ `mtimecmp`, the MTIP of that hart is set to 1, and if MTIE and the global enable bit satisfy the conditions, an M-mode timer interrupt is raised. The handler writes a new, larger value of `mtimecmp`, which clears MTIP and schedules the next interrupt at that time.

`mtime` and `mtimecmp` are not CSRs but **memory-mapped I/O** registers, accessed with ordinary loads and stores. The reason is that `mtime` is shared by all harts and counts at a fixed frequency independent of each core's clock frequency and power state, so it is best placed in a separate, always-powered platform component; when U or S-mode needs to read the time, it uses `rdtime` to read the CSR `time`, a read-only copy of `mtime`. In an FPGA implementation, one can build a **bus slave** for these two registers just as for a serial port, and redirect accesses to their addresses to it in the memory access stage.

In RV32 the 64-bit `mtimecmp` can only be written as two 32-bit halves, and the intermediate state may be smaller than both the old and the new value, producing a spurious interrupt. The safe sequence given by the specification first writes the low 32 bits as all ones:

```asm
    # new comparand is in a1:a0 (high:low)
    li  t0, -1
    la  t1, mtimecmp
    sw  t0, 0(t1)       # low word = 0xFFFFFFFF: no smaller than the old value
    sw  a1, 4(t1)       # high word: no smaller than the new value
    sw  a0, 0(t1)       # low word: the new value
```

A timer interrupt handler usually adds a fixed interval (such as the count corresponding to 10 ms) to `mtimecmp` and then calls the scheduler. Linux runs in S-mode and asks M-mode through an SBI call to set `mtimecmp` on its behalf, after which M-mode forwards the interrupt to the kernel as an S-mode timer interrupt. Both directions trap into M-mode, which is costly, so the Sstc extension adds S-mode's own compare register `stimecmp` (CSR `0x14D`): when `time` $\ge$ `stimecmp`, an S-mode timer interrupt is raised directly, and the kernel no longer has to go through M-mode.

### 10.6.2. Preemptible Handling

Switching, in the middle of handling one interrupt, to handle an interrupt of higher priority is called preemptible (nested) handling. The hardware does not support automatic nesting: there is only one copy of `mepc`, `mcause`, `mtval`, and of MPIE and MPP in `mstatus`, and once interrupts are enabled inside a handler, a new trap would overwrite them. A preemptible handler therefore has to:

1. Before enabling interrupts, save `mepc`, `mcause`, `mtval`, and `mstatus` on the stack;
2. Leave in `mie` only the interrupts of higher priority than the current one, and then set `mstatus.MIE` to let them interrupt it;
3. When finished, first disable interrupts, then restore these CSRs from the stack, and finally execute `mret`.

Synchronous exceptions can occur even with interrupts disabled (the handler itself accesses an illegal address), so during the phase in which it saves critical state, the handler must neither enable interrupts nor raise an exception.

### 10.6.3. wfi

`wfi` (wait for interrupt) tells the hardware that the current hart has no useful work to do and may stop (for example by stopping the clock to enter a low-power state) until some individually enabled interrupt is pending, that is, `mie & mip` $\ne 0$; it is unaffected by the global enable bits MIE and SIE and by delegation. If an interrupt arrives during the **stall** and meets the conditions for a response, the trap is taken at the instruction after `wfi`, with `mepc` $=$ the address of `wfi` $+ 4$, and execution continues after `wfi` on return. The specification allows an implementation to resume execution early at any time, so treating `wfi` as a no-op is a legal implementation; for this reason it is usually placed in a loop:

```asm
idle:
    wfi                 # sleep until some enabled interrupt is pending
    j    idle           # the scheduler is entered from the interrupt handler
```

Executing `wfi` with interrupts disabled (MIE $= 0$) is also meaningful: the hart wakes up when an interrupt arrives but does not trap, and continues with the next instruction, after which software checks `mip` itself.

## 10.7. Protection: U-mode and Physical Memory Protection

With only M-mode, all code has full authority, and one faulty program can corrupt the whole system. With U-mode added, untrusted code runs in U-mode: executing a privileged instruction (such as `mret`) or accessing an M-mode CSR (such as `mstatus`) raises an illegal instruction exception, and any trap occurring in U-mode hands control to M-mode. The way from M-mode into U-mode is the `mret` of §10.5.4. But this is not enough: a U-mode program can still use loads and stores to access any physical address, including the code, data, and device registers of M-mode.

**Definition 10.7.1 (Physical Memory Protection)** The hardware mechanism, configured by M-mode, that restricts the read, write, and execute permissions of lower privilege levels (and of M-mode itself when locked) by regions of physical addresses is called **physical memory protection** (PMP).

RISC-V PMP has up to 64 entries; entry $i$ consists of the address register `pmpaddr`$i$ and an 8-bit configuration field in the `pmpcfg` registers (each `pmpcfg` register of RV32 holds 4 fields). The bits of a configuration field are: R (bit 0, readable), W (bit 1, writable), X (bit 2, executable), A (bits 4:3, address-matching mode), and L (bit 7, lock: once set, the entry also applies to M-mode and cannot be modified until reset). The four values of A:

| A | Name | Region matched |
|---|---|---|
| `00` | OFF | the entry has no effect |
| `01` | TOR (top of range) | `pmpaddr`$_{i-1} \le$ address $<$ `pmpaddr`$_i$ (the lower bound of entry 0 is 0) |
| `10` | NA4 | the 4 bytes starting at `pmpaddr`$_i$ |
| `11` | NAPOT | a region of $2^{k+3}$ bytes aligned to its own size, where $k$ is the number of trailing ones in `pmpaddr`$_i$ |

`pmpaddr` holds the address shifted right by 2 bits (RV32 can thus cover 34-bit physical addresses). The checking rule is: the lowest-numbered entry that matches the access address decides whether the access is allowed; when no entry matches, M-mode accesses are allowed, and S and U-mode accesses (as long as at least one entry is implemented) are always denied. A denied access raises an instruction, load, or store access fault.

**Example 10.7.1** Let a U-mode program read, write, and execute only the 4 MiB of memory at `0x80400000`–`0x807FFFFF`, and read and write the 8-byte serial port registers starting at address `0x10000000`:

- Entry 0: `pmpaddr0` $=$ `0x80400000 >> 2` $=$ `0x20100000`, A = OFF, serving only as the lower bound of entry 1;
- Entry 1: `pmpaddr1` $=$ `0x80800000 >> 2` $=$ `0x20200000`, A = TOR, RWX; the configuration field is $01_2 \ll 3 = 01000_2$ for A plus $111_2$ for RWX, that is, `0x0F`;
- Entry 2: an 8-byte NAPOT region, $k = 0$, `pmpaddr2` $=$ `0x10000000 >> 2` $=$ `0x04000000`, A = NAPOT, RW; the configuration field is `0x18` $+$ `0x03` $=$ `0x1B`.

The three fields are placed in bytes 0, 1, and 2 of `pmpcfg0`:

```asm
    li   t0, 0x20100000
    csrw pmpaddr0, t0
    li   t0, 0x20200000
    csrw pmpaddr1, t0
    li   t0, 0x04000000
    csrw pmpaddr2, t0
    li   t0, 0x001B0F00     # cfg2 = NAPOT|R|W, cfg1 = TOR|R|W|X, cfg0 = OFF
    csrw pmpcfg0, t0
```

To describe a 64 KiB NAPOT region `0x80000000`–`0x8000FFFF`, we have $2^{k+3} = 2^{16}$, so $k = 13$ and `pmpaddr` $=$ `(0x80000000 >> 2) | 0x1FFF` $=$ `0x20001FFF`.
:::

PMP provides memory protection at very low hardware cost and can be regarded as a simplified form of segment protection, suitable for embedded systems that need isolation. Its limitations are also obvious: the number of regions is fixed, so it does not scale to complex applications; each region must be contiguous in physical memory, which easily causes fragmentation; and it cannot place part of the contents on secondary storage to be loaded on demand. These problems are solved by paged **virtual memory**, which requires S-mode.

## 10.8. S-mode and Trap Delegation

S-mode has more privilege than U-mode and less than M-mode, and is intended for modern operating systems such as Linux, FreeBSD, and Windows: it provides paged virtual memory (`satp`, `sfence.vma`, [4.10.14](/4.10.14)), cannot use M-mode CSRs and instructions, and is likewise subject to PMP.

By default, any trap occurring at any privilege level enters M-mode. If the operating system runs in S-mode, every system call and every page fault of a user program must first enter M-mode and then be handed over by M-mode software to S-mode, and the extra hand-off clearly slows handling.

**Definition 10.8.1 (Trap Delegation)** The mechanism, configured by a higher privilege level, by which specified synchronous exceptions or interrupts trap directly into a lower privilege level to be handled there, without passing through the higher level, is called **trap delegation**. In RISC-V, M-mode delegates them to S-mode with `medeleg` (`0x302`, indexed by the exception code of `mcause`; each bit corresponds to one synchronous exception) and `mideleg` (`0x303`, each bit corresponds to one interrupt).

Delegation follows one principle: a trap never enters a privilege level lower than the one in which it occurred. Hence a trap occurring in M-mode is always handled in M-mode even if the corresponding bit is delegated; a trap occurring in S-mode is handled in M or S-mode; a trap occurring in U-mode is handled in M or S-mode, never in U-mode. For example, `medeleg[15]` $= 1$ delegates the store page fault to S-mode, and `mideleg[5]` $= 1$ delegates the S-mode timer interrupt to S-mode. In a typical Linux system, OpenSBI in M-mode delegates to the kernel instruction address misaligned, breakpoint, `ecall` from U-mode, and the three page faults (exception codes 0, 3, 8, 12, 13, 15), as well as the three S-mode interrupts (bits 1, 5, 9), and handles itself only `ecall` from S-mode (SBI calls), M-level interrupts, and the few cases that need emulation.

S-mode has a set of CSRs corresponding to those of M-mode: `sstatus`, `sie`, `sip`, `stvec`, `sscratch`, `sepc`, `scause`, `stval`. Among them `sstatus` is not an independent register but a view of the fields of `mstatus` visible to S-mode (SIE, SPIE, SPP, SUM, MXR, and so on); `sie` and `sip` are likewise subsets of `mie` and `mip`, in which only the bits of interrupts delegated by `mideleg` are readable and writable, and the rest are always 0. Interrupts delegated to S-mode are masked by S-mode software itself.

Trap entry and return in S-mode are exactly symmetric to those of M-mode. When a trap delegated to S-mode occurs, the hardware atomically does the following: `sepc` $\gets$ the resume point, `scause` and `stval` $\gets$ the cause and extra information, `sstatus.SPIE` $\gets$ `sstatus.SIE` and `SIE` $\gets 0$, `sstatus.SPP` $\gets$ the privilege level before the trap (U or S), privilege level $\gets$ S, and PC $\gets$ `stvec`. `sret` sets SIE $\gets$ SPIE, privilege level $\gets$ SPP, SPIE $\gets 1$, SPP $\gets$ U, and PC $\gets$ `sepc`. If `mstatus.TSR` $= 1$, executing `sret` in S-mode traps into M-mode, which lets a hypervisor intercept it.

A RISC-V system running Linux thus has three layers of software, each using `ecall` to request services from the layer above:

```mermaid
flowchart TB
  U["U-mode: applications"] -- "ecall (system call)<br/>page fault, illegal instruction" --> S["S-mode: operating system kernel"]
  S -- "sret" --> U
  S -- "ecall (SBI call: set timer, inter-processor interrupt, shutdown)" --> M["M-mode: SBI firmware (OpenSBI)"]
  M -- "mret" --> S
  HW["timer, inter-processor, external interrupts"] --> M
  HW -- "delegated S-level interrupts" --> S
```

In this division of labor, the hardware is responsible for the atomic state transitions at trap entry and return, and the operating system is responsible for everything else: dispatching system calls, scheduling processes, context switching, and handling page faults, which are discussed in [4.11.1](/4.11.1), [4.11.2](/4.11.2), and [4.11.4](/4.11.4).

## 10.9. Interrupt Sources and Interrupt Controllers

Each RISC-V hart has only a few interrupt inputs in `mip`: the software interrupt, timer interrupt, and external interrupt (one set each for M and S levels), and a few local interrupts such as counter overflow. The dozens or hundreds of devices in a system cannot be connected to a hart directly; their interrupts are first collected by an interrupt controller.

| Type | Source | Use | Component that provides it |
|---|---|---|---|
| software interrupt (MSIP, SSIP) | software writes 1 to a memory-mapped register | one hart notifies another (inter-processor interrupt), e.g. to ask other cores to flush their TLBs | MSWI/SSWI of CLINT or ACLINT |
| timer interrupt (MTIP, STIP) | `mtime` $\ge$ `mtimecmp` (or `stimecmp` of Sstc) | time-sharing, timekeeping | MTIMER of CLINT or ACLINT |
| external interrupt (MEIP, SEIP) | external interrupt controller | almost all peripherals: serial port, network card, disk controller | PLIC or AIA |

**Definition 10.9.1 (Interrupt Controller)** The component that collects the requests of multiple interrupt sources, arbitrates them according to priorities and mask settings, and then sends the selected request to the processor and reports its source number is called an **interrupt controller**.

The CLINT (core-local interruptor) was originally a SiFive design that places each hart's `msip` and `mtimecmp` and the shared `mtime` in one memory-mapped address range; the ACLINT is its standardized version, which splits the timer and the software interrupts into independent devices and adds S-level software interrupts.

The PLIC (platform-level interrupt controller) is the standard controller for external interrupts. It numbers interrupt sources from 1 to 1023 (0 means "no interrupt"), assigns each source a priority (0 means never interrupt), and gives each context (one privilege level of one hart) a set of enable bits and a priority threshold. An external interrupt proceeds as follows:

1. A device raises a request, and the PLIC sets the pending bit of the corresponding source;
2. For each context, the PLIC selects, among the sources that are enabled, pending, and of priority above the threshold, the one with the highest priority, and signals MEIP or SEIP of that hart;
3. After the hart traps, the handler reads the claim register of the PLIC to obtain the number of the interrupt source, and the pending bit of that source is cleared at the same time;
4. The handler services the device (reads serial port data, acknowledges the receive queue of the network card);
5. The handler writes the same number back to the complete register, and only then will the PLIC forward interrupts of that source again.

PLIC interrupts are carried by wires, so the number of sources and the routing are quite fixed, which is not flexible enough for servers with many cores that need virtualization. The AIA (advanced interrupt architecture), ratified in 2023, uses message-signaled interrupts (MSI) instead: a device delivers an interrupt to the IMSIC (incoming MSI controller) of the target hart with an ordinary memory write, and each hart can have hundreds or thousands of interrupt numbers; devices that still use wired interrupts are converted to MSIs, or delivered directly, through the APLIC. The AIA also adds CSRs (`mtopi`, `stopi`) at the M and S levels to query the highest-priority pending interrupt, and supports delivering interrupts directly to virtual machines. x86 has followed the same path: from the 8259A to the APIC, and then to the MSI/MSI-X of PCIe ([4.10.17](/4.10.17)).

```mermaid
flowchart LR
  subgraph Devices["Peripherals"]
    D1["serial port"]
    D2["network card"]
    D3["disk controller"]
  end
  D1 --> PLIC["PLIC<br/>priorities, enable bits, threshold<br/>claim / complete"]
  D2 --> PLIC
  D3 --> PLIC
  PLIC -- "MEIP / SEIP" --> H0["hart 0"]
  PLIC -- "MEIP / SEIP" --> H1["hart 1"]
  CL["ACLINT<br/>mtime, mtimecmp, msip"] -- "MTIP / MSIP" --> H0
  CL -- "MTIP / MSIP" --> H1
```

## Summary

| Topic | Key points |
|---|---|
| Concepts | exceptions (synchronous, caused by instructions) and interrupts (asynchronous, from outside); by where execution resumes: traps, faults, aborts; in RISC-V, a trap is the transfer of control |
| General sequence | hardware: detect, disable interrupts, save the resume point and cause, switch privilege level, enter the handler by cause; software: save registers, dispatch and handle, restore; hardware: a special return instruction. Entry is either single-entry or vectored (Definition 10.1.1) |
| Multicycle processor | add `mepc`, `mcause`, and exception states; interrupts are checked between instructions |
| Pipeline | an exception is a control hazard, implemented with a flush; it travels with the instruction to the commit point and is taken there, earliest instruction first, giving precise exceptions (Definition 10.3.1); nothing irrevocable before the commit point |
| Privilege levels | M (required), S, U; privilege level (Definition 10.4.1), hart (Definition 10.4.2) |
| CSRs | 12-bit address whose top 4 bits encode read/write permission and the lowest privilege level (Definition 10.4.3); `csrrw`/`csrrs`/`csrrc` and their immediate forms are atomic read-modify-write operations |
| Trap and return | Algorithm 10.5.1 and Algorithm 10.5.2: `mepc`, `mcause`, `mtval`, MPIE ← MIE, MIE ← 0, MPP ← previous privilege level, PC ← `mtvec`; `mret` restores in reverse, with MPP ← lowest privilege level; the return address of `ecall` is advanced by software by 4 |
| Timer interrupts | memory-mapped `mtime` and `mtimecmp`; `stimecmp` of Sstc; nesting requires software to save CSRs; `wfi` waits until `mie & mip` is nonzero |
| Protection | U-mode forbids privileged instructions and CSRs; physical memory protection (Definition 10.7.1) restricts access by physical address region |
| S-mode | trap delegation (Definition 10.8.1): `medeleg`, `mideleg`; `sstatus` is a view of `mstatus`; a trap never enters a lower privilege level |
| Interrupt controllers | software and timer interrupts come from CLINT/ACLINT, external interrupts from PLIC or AIA (Definition 10.9.1); claim/complete of the PLIC |

## Questions

1. In a five-stage pipeline that commits exceptions in the MEM stage, a `sw` instruction is past EX but has not yet written memory in MEM, and the instruction right behind it is found in ID to be illegal. How should the processor respond? Conversely, if `sw` has an access fault in MEM while the `lw` ahead of it has just written back in WB, how should it respond?

   **Answer** In the first case, `sw` has no exception and writes memory normally in MEM; the exception record of the illegal instruction is taken only when it reaches MEM, by which time `sw` has completed, and `mepc` points to the illegal instruction. In the second case, `sw` is detected to have an access fault in MEM and must not write memory; the `lw` ahead of it is already past the commit point and writes back as usual; `mepc` points to `sw`, `mtval` is the faulting address, and all instructions after `sw` are discarded. In both cases the processor state stops exactly before the faulting instruction, satisfying the definition of a precise exception.

2. Let `mtvec` $=$ `0x00000201`. To what value is the PC set on an S-mode external interrupt (not delegated) and on a load page fault? What if `mtvec` $=$ `0x00000200`?

   **Answer** The two lowest bits are MODE $= 1$ (vectored mode) and BASE $=$ `0x200`. The exception code of the S-mode external interrupt is 9, so the entry is `0x200` $+ 4 \times 9 =$ `0x224`; the load page fault is a synchronous exception, so its entry is BASE $=$ `0x200`. With `mtvec` $=$ `0x200`, MODE $= 0$, both enter `0x200`, and software reads `mcause` to dispatch.

3. Why must `mepc` be advanced by 4 when handling `ecall` but not when handling a timer interrupt? What about handling a page fault?

   **Answer** For a synchronous exception, `mepc` points to the instruction that caused it. `ecall` has already served its purpose (requesting a service), so on return the next instruction should execute; without the addition of 4, it would trap again in an endless loop. For a timer interrupt, `mepc` points to the next instruction not yet executed, and returning there continues correctly. After the kernel has loaded the page for a page fault, the faulting load/store must execute again, so `mepc` stays unchanged.

4. What kind of registers are the CSR addresses `0x7C0` and `0xB02`? What is the result of executing `csrr a0, 0x300` in U-mode?

   **Answer** `0x7C0`: `[11:10]` $= 01$ is read/write and `[9:8]` $= 11$ means accessible only from M-mode (`0x7C0`–`0x7FF` are reserved for vendor-defined M-mode read/write CSRs). `0xB02`: `[11:10]` $= 10$ is read/write and `[9:8]` $= 11$ is M-mode; this is `minstret`, the instruction counter writable in M-mode. `0x300` is `mstatus`, whose lowest privilege level for access is M, so accessing it in U-mode raises an illegal instruction exception (`mcause` $= 2$) and traps into M-mode.

5. Why does `mret` set MPP to the lowest privilege level instead of leaving it unchanged? Imagine a preemptible M-mode handler that forgets to save MPP; what happens?

   **Answer** Suppose handler A traps from U-mode (MPP $=$ U) and, after enabling interrupts, is interrupted by another interrupt B: when B traps, MPP is changed to M (B occurs in M-mode). The `mret` of B returns to A and sets MPP to U. When A finally executes `mret`, MPP happens to be U again, which looks correct, but only by coincidence. If A had trapped from S-mode, it would wrongly return to U-mode, with the wrong privilege and address space, and the problem would show up at once as a program crash. If `mret` left MPP unchanged, MPP would still be M after B returns, and the `mret` of A would silently stay in M-mode, continuing to run user code with the highest privilege, an error that is hard to find and endangers security. The correct approach is for A to save `mstatus` (including MPP) before enabling interrupts and restore it before returning.

6. Why does RISC-V require precise exceptions, while some early machines provided only imprecise ones? What is the key constraint for implementing precise exceptions in a pipeline?

   **Answer** Precise exceptions give the operating system a clean breakpoint: after a page fault the instruction can simply be re-executed, and system calls and breakpoint debugging also depend on a well-defined `mepc`; imprecise exceptions push the burden of inferring the situation onto software and are almost unusable in a virtual memory system. The long pipelines and multiple parallel functional units of early machines made it hard to guarantee that "all earlier instructions have completed and no later instruction has taken effect," so they gave up precision for speed. The key constraint is that exceptions are taken in program order at the commit point, and no instruction before the commit point may produce an irrevocable side effect (writing the register file, writing memory, writing a CSR, changing the privilege level).

7. (Design problem) Add timer interrupts to a five-stage pipelined RISC-V processor that has only M-mode, and list the components and modifications required.

   **Answer** Key points: (1) implement `mstatus` (MIE, MPIE), `mie` (MTIE), `mip` (MTIP, read-only), `mtvec`, `mepc`, `mcause` in the CSR file, along with the CSR instructions and `mret`; (2) a bus slave that implements the 64-bit `mtime` (incremented every clock or divided clock) and `mtimecmp`, with the comparison `mtime >= mtimecmp` driving MTIP; (3) in the IF or ID stage, check `mstatus.MIE & mie.MTIE & mip.MTIP`, and when it holds, tag the current instruction with an interrupt mark so that it produces no more side effects; (4) when the tagged instruction reaches the commit point, write `mepc` $\gets$ the address of that instruction and `mcause` $\gets$ `0x80000007`, set MPIE $\gets$ MIE and MIE $\gets 0$, flush the pipeline, and set PC $\gets$ `mtvec`; (5) `mret` executes at the commit point: MIE $\gets$ MPIE, MPIE $\gets 1$, PC $\gets$ `mepc`, and the instructions after it are flushed; (6) the software handler updates `mtimecmp` to clear MTIP.
