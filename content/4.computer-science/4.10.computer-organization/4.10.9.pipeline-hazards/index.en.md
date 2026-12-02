---
title: Pipeline Hazards
description: Structural, data, and control hazards; the register file and separate instruction and data memories; RAW, WAR, and WAW, and why only RAW occurs in the five-stage pipeline; stalling, the forwarding datapath and its detection conditions, detecting and stalling for load-use hazards, compiler scheduling; control hazards, including stalling, moving the branch earlier, predict-not-taken with flushing, and delayed branches; dynamic branch prediction with the branch history table, the two-bit saturating counter, the branch target buffer, and modern predictors; the effect of hazards on CPI; a brief introduction to superscalar and out-of-order execution.
source_hash: b70576398c23
---

The five-stage **pipeline** of the previous chapter ([4.10.8](/4.10.8)) completes one instruction per clock cycle in the ideal case, but overlapping the execution of instructions causes three kinds of problems: the hardware resources are not enough, an operand needed has not yet been computed, and the address of the next instruction is not yet known. This chapter discusses in turn the causes of these three kinds of hazards and how to detect and resolve them: adding resources, stalling the **pipeline**, forwarding a result directly to the component that needs it, letting the compiler reorder instructions, and predicting the direction of a branch and flushing the pipeline when the prediction is wrong. The hardware that handles hazards is the most complex and error-prone part of a pipeline design, and the stalls caused by hazards determine the actual CPI of the pipeline. The chapter ends with a brief introduction to techniques that go beyond the five-stage pipeline, namely superscalar and out-of-order execution, which issue several instructions per cycle. Another kind of event that interrupts the normal flow of the pipeline, besides hazards, is the exception and the interrupt, which are discussed in [4.10.10](/4.10.10).

## 9.1. Classification of Hazards and Structural Hazards

### 9.1.1. Classification of Hazards

**Definition 9.1.1 (Hazard)** A situation in a pipeline that prevents the next instruction from executing in its scheduled clock cycle is called a pipeline **hazard**. By cause there are three kinds: when the overlapped execution of instructions needs more hardware resources than are available, it is called a **structural hazard**; when an instruction depends on the result of an earlier instruction and that result is not yet available when needed, it is called a **data hazard**; when an instruction that rewrites PC, such as a branch or jump, leaves the next instruction to fetch undetermined, it is called a **control hazard**.

Any hazard can be eliminated in the simplest way: stall the pipeline and make the later instructions wait until the hazard disappears. Stalling is always correct, but every stalled cycle adds one cycle to CPI. The techniques of this chapter all aim to stall less or not at all.

### 9.1.2. The Register File

Each instruction reads at most two registers in the ID stage and writes at most one in the WB stage. In the same cycle, the instruction in ID reads the register file while another instruction in WB writes it. The register file has two independent read ports and one independent write port ([4.10.6](/4.10.6#sec-6.2)), so three accesses can be completed in one cycle, and there is no structural hazard.

One more problem remains: if the register written in WB is exactly the one that ID wants to read, ID should read the new value. The usual approach is to let the register file write in the first half of the cycle and read in the second half; for an edge-triggered register file, the equivalent is to add a bypass inside the register file, which outputs the data being written directly when the read address equals the write address and the write enable is active. This chapter assumes that the register file has this "write first, then read" property.

### 9.1.3. Memory

If instructions and data are stored in the same single-ported memory, then in the cycle in which `lw` or `sw` accesses data in the MEM stage, the third instruction after it needs to fetch an instruction in the IF stage, and the two conflict. This conflict exists even in the single-cycle processor (one cycle must both fetch an instruction and access memory), and a pipelined processor can resolve it by stalling instruction fetch:

**Example 9.1.1** With only one memory, the fetch of the third instruction after `lw` is delayed by one cycle ("stall" means no instruction is fetched in that cycle, that is, a **bubble**):

| Instruction \ Cycle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| `lw` | IF | ID | EX | MEM | WB | | | | |
| instruction 1 | | IF | ID | EX | MEM | WB | | | |
| instruction 2 | | | IF | ID | EX | MEM | WB | | |
| instruction 3 | | | | stall | IF | ID | EX | MEM | WB |

If memory-access instructions are $35\%$ of the program (the mix of Example 6.5.2) and each stalls instruction fetch for one cycle, then $\mathrm{CPI} = 1 + 0.35 = 1.35$.

:::

The way to resolve the memory structural hazard is to duplicate the resource: use a dual-ported memory, with one port for instruction fetch and the other for data access; or use two memories, one for instructions and one for data. In real computers there is only one **main memory**, but the first-level **cache** of the processor is split into an instruction cache and a data cache, which implements the **Harvard architecture** at the L1 level; misses in both are then handled by the unified next-level cache and main memory.

In addition, multicycle components that are not pipelined also cause structural hazards: for example, with a divider that takes 32 cycles, if two adjacent instructions are both divisions, the second must wait. The solution is again to stall, or to pipeline the component or duplicate it.

## 9.2. Data Hazards

### 9.2.1. Types of Data Hazards

A pipeline changes the relative times at which instructions read and write operands, so that the order in which they read and write operands may differ from the order in sequential execution.

**Definition 9.2.1** Let instruction $i$ enter the pipeline before instruction $j$. If $j$ reads a register that $i$ writes, and in the overlapped execution $j$ may read it before $i$ writes it and so read the old value, this is called a **read after write** (RAW) hazard; if $j$ writes a register that $i$ reads, and $j$ may write it before $i$ reads it, so that $i$ reads the new value, this is called a **write after read** (WAR) hazard; if $i$ and $j$ write the same register, and $j$ may write before $i$, so that the value left at the end is that of $i$, this is called a **write after write** (WAW) hazard.

RAW corresponds to a true data dependence: $j$ needs a value computed by $i$, and it is the most common data hazard. WAR and WAW arise only because two instructions happen to use the same register name, without passing any data, and they can be eliminated by switching to another register (the **register renaming** of §9.6).

Only RAW hazards occur in the five-stage pipeline:

- There is no WAR: all instructions read registers in ID and write registers in WB, and they flow in program order, so the WB of a later instruction is always after the ID of an earlier one.
- There is no WAW: only the WB stage writes registers, and instructions reach WB in order, so the order of writing is the program order.

If the structure of the pipeline is changed, WAW can appear. For example, move the write back of ALU results forward to cycle 4 and let data-memory access take two stages:

| Instruction \ Cycle | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| `lw x1, 0(x2)` | IF | ID | EX | MEM1 | MEM2 | WB |
| `add x1, x2, x3` | | IF | ID | EX | WB | |

`add` writes `x1` in cycle 5 and `lw` writes it in cycle 6, so the final value of `x1` is that of `lw`, whereas the program requires that of `add`. Likewise, memory accesses occur only in the MEM stage and in order, so this pipeline has no data hazards through memory locations either.

### 9.2.2. Examples

**Example 9.2.1** Consider the instruction sequence

```asm
add x5, x6, x7
sub x8, x5, x9
and x10, x5, x11
or  x12, x5, x13
xor x14, x5, x15
```

The four later instructions all use the result `x5` of `add`. `add` writes `x5` in the WB stage of cycle 5; the times at which the instructions read `x5` in ID are:

| Instruction \ Cycle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| `add x5, x6, x7` | IF | ID | EX | MEM | WB | | | | |
| `sub x8, x5, x9` | | IF | ID | EX | MEM | WB | | | |
| `and x10, x5, x11` | | | IF | ID | EX | MEM | WB | | |
| `or x12, x5, x13` | | | | IF | ID | EX | MEM | WB | |
| `xor x14, x5, x15` | | | | | IF | ID | EX | MEM | WB |

`sub` (cycle 3) and `and` (cycle 4) read `x5` before it is written, so there are two RAW hazards; `or` reads in cycle 5, the same cycle as the write, and because the register file writes first and then reads, it reads the new value; `xor` has no problem. If the register file could not write first and then read, `or` would also have a hazard, three in all.

:::

A pipeline with no other measures can only make `sub` wait in the ID stage until `add` has written back: when the hazard detection logic in ID finds that an instruction in the EX or MEM stage (and also the WB stage, if the register file cannot write first and then read) will write a register this instruction reads, it stalls the IF and ID stages and sends a bubble into the EX stage. `sub` waits two cycles, and `and` is delayed with it:

| Instruction \ Cycle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| `add x5, x6, x7` | IF | ID | EX | MEM | WB | | | | | |
| `sub x8, x5, x9` | | IF | ID | ID | ID | EX | MEM | WB | | |
| `and x10, x5, x11` | | | IF | IF | IF | ID | EX | MEM | WB | |

In cycles 4 and 5 the EX stage executes a bubble. If every instruction depends on the previous one, the CPI of such a pipeline is close to 3, and the pipeline has almost lost its purpose.

### 9.2.3. Forwarding

Looking at Example 9.2.1, we see that the result of `add` has been computed at the end of cycle 3 (the end of the EX stage) and stored in EX/MEM, while `sub` does not actually use it until the EX stage of cycle 4. If the result is sent directly from EX/MEM to the input of the ALU, there is no need to wait for it to be written to the register file.

**Definition 9.2.2 (Forwarding)** The technique of eliminating a data hazard by sending a result, without waiting for it to be written back to the register file, directly from the **pipeline register** that holds it to the input of the component that needs it is called **forwarding**, also called bypassing.

This requires changes to the datapath: a 3-to-1 multiplexer, ForwardA and ForwardB, is added in front of each of the two ALU inputs (before ASel and BSel), together with a forwarding unit that produces their select signals. The forwarding unit compares the source register numbers of the instruction in EX with the destination register numbers of the instructions in the next two stages, so ID/EX must hold the numbers of rs1 and rs2 ([4.10.8](/4.10.8#sec-8.4.2)).

![A pipeline with forwarding and hazard detection (partial): each of the two ALU inputs is preceded by a forwarding multiplexer that can select the value read from the register file, the result of the previous instruction in EX/MEM, or the result of the instruction two earlier in MEM/WB; the forwarding unit compares rs1 and rs2 in ID/EX with rd in EX/MEM and MEM/WB; the hazard detection unit, on finding a load-use hazard in ID, stalls PC and IF/ID and sends a bubble into ID/EX](./plots/forwarding-datapath.py)

| Select signal | Source | Meaning |
|---|---|---|
| ForwardA $= 00$ | ID/EX | the operand comes from the register file (no hazard) |
| ForwardA $= 10$ | EX/MEM | the operand is the result of the previous instruction |
| ForwardA $= 01$ | MEM/WB | the operand is the result of the instruction two earlier (an ALU result or data read from memory) |

The values of ForwardB are the same. There are two sets of detection conditions. EX hazard (previous instruction):

```text
if (EX/MEM.RegWEn and EX/MEM.rd != 0 and EX/MEM.rd == ID/EX.rs1)  ForwardA = 10
if (EX/MEM.RegWEn and EX/MEM.rd != 0 and EX/MEM.rd == ID/EX.rs2)  ForwardB = 10
```

MEM hazard (instruction two earlier):

```text
if (MEM/WB.RegWEn and MEM/WB.rd != 0
    and not (EX/MEM.RegWEn and EX/MEM.rd != 0 and EX/MEM.rd == ID/EX.rs1)
    and MEM/WB.rd == ID/EX.rs1)  ForwardA = 01
if (MEM/WB.RegWEn and MEM/WB.rd != 0
    and not (EX/MEM.RegWEn and EX/MEM.rd != 0 and EX/MEM.rd == ID/EX.rs2)
    and MEM/WB.rd == ID/EX.rs2)  ForwardB = 01
```

Every term in the conditions has a reason:

- RegWEn: only an instruction that really writes a register needs to be forwarded; the rd field of `sw` and of branches is not a register number.
- $\mathrm{rd} \ne 0$: `x0` is always $0$, so the result of an instruction that writes it (such as `addi x0, x0, 0`, i.e., `nop`) must not be forwarded.
- The "not" term in the MEM hazard handles the double data hazard. In

  ```asm
  add x1, x1, x2
  add x1, x1, x3
  add x1, x1, x4
  ```

  the `x1` of the third instruction matches both EX/MEM (the second instruction) and MEM/WB (the first), and the latest value, the one in EX/MEM, must be used.

In Example 9.2.1, `sub` gets `x5` from EX/MEM in cycle 4 (ForwardA $= 10$), `and` gets it from MEM/WB in cycle 5 (ForwardA $= 01$), and `or` reads the new value from the register file, so the pipeline needs no stall.

In an implementation one must also note:

- What is forwarded from EX/MEM should be the value the instruction will finally write into the register. For `jal` and `jalr` this is PC $+ 4$ rather than the target address computed by the ALU, so the value to be written back must already be selected in the EX stage; what is forwarded from MEM/WB is the value selected by WBSel.
- The rs2 of a store instruction `sw` also passes through the ForwardB bypass, and the forwarded value is what goes into EX/MEM as the data to be written to memory.
- The rs2 field of an I-type instruction is part of the immediate and may coincidentally equal some rd and be "forwarded", but BSel selects the immediate, so this value is not used and correctness is unaffected.

The forwarding unit is a combinational circuit:

```systemverilog
module forward_unit (
  input  logic [4:0] ex_rs1, ex_rs2,          // sources of the instruction in EX (from ID/EX)
  input  logic [4:0] mem_rd, wb_rd,           // destinations in EX/MEM and MEM/WB
  input  logic       mem_reg_wen, wb_reg_wen,
  output logic [1:0] fwd_a, fwd_b             // 00: register file, 10: EX/MEM, 01: MEM/WB
);
  function automatic logic [1:0] select(input logic [4:0] rs);
    if (mem_reg_wen && mem_rd != 5'd0 && mem_rd == rs)    return 2'b10;  // the most recent result wins
    else if (wb_reg_wen && wb_rd != 5'd0 && wb_rd == rs)  return 2'b01;
    else                                                  return 2'b00;
  endfunction

  always_comb begin
    fwd_a = select(ex_rs1);
    fwd_b = select(ex_rs2);
  end
endmodule
```

### 9.2.4. Load-Use Hazards

Forwarding cannot resolve all data hazards.

**Definition 9.2.3 (Load-Use Hazard)** The data a load instruction reads from memory is available only at the end of the MEM stage; if the instruction immediately after it needs that data already in the EX stage, then even with forwarding it is too late. This kind of data hazard is called a **load-use hazard**.

Suppose `sub x8, x5, x7` immediately follows `lw x5, 0(x6)`: the data of `lw` enters MEM/WB at the end of cycle 4, while `sub` needs it at the start of its EX stage in cycle 4, so the data would have to flow backward by one cycle, which is impossible. The only way is to let `sub` enter EX one cycle later and then forward from MEM/WB.

**Definition 9.2.4 (Pipeline Stall)** Keeping the instructions in a given stage and all earlier stages unchanged for the next cycle, while sending a no-operation instruction into the later stage, is called a **pipeline stall**; the no-operation instruction sent in is called a **bubble**.

Load-use hazards are detected by the hazard detection unit in the ID stage:

```text
if (ID/EX is a load and ID/EX.rd != 0
    and (ID/EX.rd == IF/ID.rs1 or ID/EX.rd == IF/ID.rs2))  stall the pipeline
```

That is, the EX stage holds a load instruction and the instruction in ID reads its destination register. Once this is detected, the pipeline stalls for one cycle:

- PC is held, and the same instruction is fetched again in the next cycle;
- IF/ID is held, and the instruction in ID is decoded again in the next cycle;
- the control signals in ID/EX are all cleared, that is, a bubble is sent into the EX stage; it flows through the later stages without writing any state.

**Example 9.2.2** The stall for a load-use hazard:

| Instruction \ Cycle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| `lw x5, 0(x6)` | IF | ID | EX | MEM | WB | | | | |
| `sub x8, x5, x7` | | IF | ID | ID | EX | MEM | WB | | |
| `and x9, x5, x10` | | | IF | IF | ID | EX | MEM | WB | |
| `or x11, x5, x12` | | | | | IF | ID | EX | MEM | WB |

The hazard is detected in cycle 3; in cycle 4 the EX stage holds a bubble, `sub` is still in ID, and `and` is still in IF. In cycle 5, `sub` gets the data of `lw` in the EX stage through the MEM/WB bypass; `and` reads the register file in ID in the same cycle as the WB of `lw` and gets the new value. The effect of the stall is the same as inserting a `nop` after `lw`.

:::

The instruction in ID does not necessarily read rs1 and rs2: `jal`, `lui`, and `auipc` read no registers, and I-type instructions do not read rs2. Adding the test "this instruction uses rs1 (rs2)" to the detection condition avoids unnecessary stalls. The combined hazard detection unit follows (ex_redirect is the branch flush of the next section; the two cannot happen together, since the EX stage cannot hold both a load and a control-transfer instruction):

```systemverilog
module hazard_unit (
  input  logic [4:0] id_rs1, id_rs2,        // sources of the instruction in ID
  input  logic       id_use_rs1, id_use_rs2,
  input  logic [4:0] ex_rd,                 // destination of the instruction in EX
  input  logic       ex_is_load,
  input  logic       ex_redirect,           // a taken branch or a jump resolved in EX
  output logic       stall_pc, stall_if_id, bubble_if_id, bubble_id_ex
);
  logic load_use;
  assign load_use = ex_is_load && ex_rd != 5'd0 &&
                    ((id_use_rs1 && ex_rd == id_rs1) || (id_use_rs2 && ex_rd == id_rs2));

  always_comb begin
    stall_pc = 1'b0; stall_if_id = 1'b0; bubble_if_id = 1'b0; bubble_id_ex = 1'b0;
    if (ex_redirect) begin            // squash the two wrong-path instructions in IF and ID
      bubble_if_id = 1'b1;
      bubble_id_ex = 1'b1;
    end else if (load_use) begin      // hold IF and ID, send a bubble into EX
      stall_pc     = 1'b1;
      stall_if_id  = 1'b1;
      bubble_id_ex = 1'b1;
    end
  end
endmodule
```

These signals connect to the stall and bubble inputs of the pipeline registers of [4.10.8](/4.10.8#sec-8.6). In a real processor, if the memory stage has to wait for memory (for example on a cache miss or when the **bus** does not respond), the whole pipeline must also stall together, and the stall of all pipeline registers is then active at the same time.

### 9.2.5. Compiler Scheduling

Load-use hazards can also be avoided in software: the **compiler** (or assembler) moves instructions that are independent of the loaded result to between the load and the instruction that uses it. This method of reordering instructions at compile time is called static scheduling.

**Example 9.2.3** For the C statements `d = a + b; e = a + c;`, suppose `a`, `b`, `c`, `d`, `e` are stored in words at offsets 0, 4, 8, 12, 16 from the base address in `x10`. The directly translated code has two load-use hazards:

```asm
lw   x6, 0(x10)      # a
lw   x7, 4(x10)      # b
add  x8, x6, x7      # stall: x7 is loaded by the previous instruction
sw   x8, 12(x10)     # d
lw   x9, 8(x10)      # c
add  x11, x6, x9     # stall: x9 is loaded by the previous instruction
sw   x11, 16(x10)    # e
```

The 7 instructions need $4 + 7 + 2 = 13$ cycles (4 cycles for filling, 1 cycle per instruction, 2 stalls). Moving the third load earlier:

```asm
lw   x6, 0(x10)
lw   x7, 4(x10)
lw   x9, 8(x10)
add  x8, x6, x7      # x7 forwarded from MEM/WB, no stall
sw   x8, 12(x10)     # x8 forwarded from EX/MEM
add  x11, x6, x9     # x9 loaded two instructions earlier
sw   x11, 16(x10)
```

There are no more stalls, and only 11 cycles are needed. The price is one more register occupied (`x9` must be allocated earlier).

:::

Another method is for the hardware to reorder execution at run time, called dynamic scheduling: it cannot truly eliminate data hazards, but when a hazard appears it lets later independent instructions execute first, avoiding processor stalls as far as possible and simplifying the compiler. Its basic idea is "issue in order, execute out of order, complete out of order", and its price is that exceptions may become imprecise: when an instruction raises an exception, later instructions may already have finished. Modern dynamic scheduling solves this problem with in-order commit (§9.6).

## 9.3. Control Hazards

### 9.3.1. The Effect of Branch Instructions

All instructions use PC in the IF stage, while a branch instruction can determine the next PC only at a later stage. In the five-stage pipeline of this course:

| Instruction | When known to be a branch | When the target address is obtained | When known whether it is taken |
|---|---|---|---|
| conditional branch | ID | EX (PC $+$ immediate) | EX (comparator) |
| `jal` | ID | EX (can also be computed in ID with an adder) | always taken |
| `jalr` | ID | EX (needs the value of rs1) | always taken |
| other instructions | ID | PC $+ 4$ | not taken |

Before the branch result is available, the IF stage has already fetched the instructions after it. Compared with data hazards, which affect only a few nearby instructions, a control hazard changes the direction of program execution and breaks the continuous flow of the pipeline, so the performance lost is often greater; and branch instructions are common, typically $15\%$ to $20\%$ of a program.

The simplest solution is to stall: once a branch is found in ID, stop fetching after it until the new PC is obtained. If the branch result comes out in EX, each branch loses 2 cycles; if, as in some designs, it is determined only in MEM, it loses 3 cycles.

| Instruction \ Cycle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| branch | IF | ID | EX | MEM | WB | | | |
| next (target or sequential) | | | | IF | ID | EX | MEM | WB |

There are two ways to reduce the loss: decide as early as possible whether the branch is taken, and compute the target address as early as possible for a taken branch.

### 9.3.2. Moving the Branch to the ID Stage

To move the branch decision to the ID stage, a target-address adder (PC $+$ immediate) and a comparator for two registers must be added in ID. When the branch is taken only one instruction, the one in IF, has been fetched wrongly, and 1 cycle is lost.

**Example 9.3.1** The `beq x1, x3, L` at address 40 decides in ID to branch to `L` at address 72 (offset $+32$ bytes):

```asm
36: sub x10, x4, x8
40: beq x1, x3, L
44: and x12, x2, x5
48: or  x13, x2, x6
...
72: L: lw x4, 50(x7)
```

| Instruction \ Cycle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| `sub` | IF | ID | EX | MEM | WB | | | |
| `beq` | | IF | ID | EX | MEM | WB | | |
| `and` (squashed) | | | IF | bubble | | | | |
| `lw x4, 50(x7)` | | | | IF | ID | EX | MEM | WB |

In cycle 3, `beq` decides in ID to branch, selects 72 as the next PC, and clears the `and` just fetched into IF/ID to a `nop`; in cycle 4 the `lw` at 72 is fetched.

:::

There are two costs. First, the ID stage must read registers, compare, and then select PC, so the path becomes longer; with the delays of Example 8.4.1 it is $30 + 100 + 80 + 20 + 20 = 250\,\mathrm{ps}$, which just does not exceed the clock cycle. Second, the comparator needs its operands already in ID, which creates new data hazards: forwarding paths to the comparator (from EX/MEM or MEM/WB) must be added; if the branch immediately follows the ALU instruction that produces its operand, 1 cycle of stall is needed, and if it immediately follows a load, 2 cycles.

### 9.3.3. Predict Not Taken and Flushing

Another approach is not to wait but to assume that the branch is not taken and fetch the following instructions as usual. When the prediction is correct nothing is lost; when it is wrong, the wrong instructions that have entered the pipeline must be squashed.

**Definition 9.3.1 (Flush)** Squashing instructions that have entered the pipeline but should not execute because of a branch, an exception, or the like, that is, clearing the control signals of the pipeline registers they occupy and turning them into bubbles, is called a pipeline **flush**.

When the branch decides in EX to be taken, the two instructions in IF and ID are on the wrong path; IF/ID and ID/EX are cleared (bubble_if_id and bubble_id_ex in the hazard_unit of §9.2.4), and PC is updated with the target address at the same time. They have not yet reached the stages that write registers or memory, so squashing them leaves no effect.

| Instruction \ Cycle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| branch $i$ (not taken) | IF | ID | EX | MEM | WB | | | |
| $i + 1$ | | IF | ID | EX | MEM | WB | | |
| $i + 2$ | | | IF | ID | EX | MEM | WB | |
| branch $i$ (taken) | IF | ID | EX | MEM | WB | | | |
| $i + 1$ (flushed) | | IF | ID | bubble | | | | |
| $i + 2$ (flushed) | | | IF | bubble | | | | |
| target | | | | IF | ID | EX | MEM | WB |

One can also predict that branches are always taken: once the target address is computed, fetch from the target, and flush in the same way when the prediction is wrong. In the five-stage pipeline the target address and the branch outcome are obtained almost at the same time, so predicting taken has no benefit; a way to obtain the target address already in the IF stage is given in §9.4.4.

### 9.3.4. Delayed Branches

**Definition 9.3.2 (Delayed Branch)** A method in which the instruction set specifies that the instructions following a branch (the instructions in the branch delay slots) are executed whether or not the branch is taken, and the effect of the branch occurs only after these instructions, is called a **delayed branch**.

The delay slots are filled by the compiler: preferably with an instruction from before the branch that is independent of it; failing that, with an instruction from the target (advantageous when the branch is often taken) or from the sequential path, but it must be harmless to execute on the other path; if nothing can be found, a `nop`. Early RISC processors (MIPS, SPARC) used one delay slot, because their pipelines fetched exactly one wrong instruction after a branch. But a delayed branch freezes the structure of one generation of pipeline into the instruction set: once the pipeline gets deeper or fetches several instructions per cycle, one delay slot is far from enough, yet it must be kept for compatibility, and exception handling is also more complicated (when the instruction in a delay slot raises an exception, one must remember that it belongs to a branch). **RISC-V** therefore has no delayed branches: the instructions after `jal`, `jalr`, and branch instructions execute only when the branch is not taken, and the work of reducing the branch penalty is left entirely to hardware branch prediction.

## 9.4. Dynamic Branch Prediction

### 9.4.1. Branch Prediction

**Definition 9.4.1 (Branch Prediction)** The technique of guessing the direction (and the target address) of a branch before its outcome is determined, continuing to fetch and execute along the guessed path, and, when the guess is wrong, flushing the instructions on the wrong path and fetching again from the correct address is called **branch prediction**. Prediction based only on static information in the instruction itself is called **static branch prediction**; prediction based on the behavior of the branch at run time is called **dynamic branch prediction**.

Examples of static prediction are "always not taken" (§9.3.3) and "predict backward branches taken and forward branches not taken": the branch at the end of a loop jumps backward and is taken most of the time. A compiler can also arrange the code using profile results so that the common path is the not-taken one. Dynamic prediction relies on a statistical regularity: if a branch was taken last time, it is more likely to be taken this time, and vice versa.

### 9.4.2. The Branch History Table

**Definition 9.4.2 (Branch History Table)** A small memory indexed by the low bits of the branch instruction address, each entry of which records whether that branch was recently taken, is called a **branch history table** (BHT), also called a branch prediction buffer.

The simplest BHT has only 1 bit per entry: predict taken if it was taken last time, otherwise predict not taken; when the prediction is wrong, the bit is inverted. Different branches may share an entry because their low address bits are the same, which only lowers prediction accuracy and does not affect correctness: a prediction is only a hint, and a wrong one is flushed.

**Example 9.4.1** The following program computes $1 + 2 + \cdots + 10$:

```asm
    addi t0, x0, 1       # i = 1
    addi t1, x0, 0       # sum = 0
    addi t3, x0, 10      # counter = 10
loop:
    add  t1, t1, t0      # sum += i
    addi t0, t0, 1       # i++
    addi t3, t3, -1      # counter--
    bne  t3, x0, loop
```

`bne` executes 10 times, taken the first 9 times and not taken the last time. Static prediction "not taken" is right only the last time, an accuracy of $1/10$. With 1-bit dynamic prediction, if this entry last stopped at "not taken" (for example because the last execution of the loop ended with a branch that was not taken), the first prediction is wrong, the 2nd to 9th are right, and the 10th is wrong again, an accuracy of $8/10$.

:::

The flaw of 1-bit prediction is that a branch that is almost always taken is mispredicted twice for every occasional not-taken outcome: once for the not-taken outcome itself and once at the next taken outcome.

### 9.4.3. The Two-Bit Predictor

**Definition 9.4.3 (Two-Bit Saturating Counter)** Each entry of the BHT uses a 2-bit counter with values 0 to 3: the counter is incremented when the branch is taken and decremented when it is not, and stops changing at 3 or 0 (saturates); a counter of 2 or 3 predicts taken, and 0 or 1 predicts not taken. Such a predictor is called a **two-bit saturating counter**.

```mermaid
stateDiagram-v2
  direction LR
  s3: 11 predict taken (strong)
  s2: 10 predict taken (weak)
  s1: 01 predict not taken (weak)
  s0: 00 predict not taken (strong)
  s3 --> s3: taken
  s3 --> s2: not taken
  s2 --> s3: taken
  s2 --> s1: not taken
  s1 --> s2: taken
  s1 --> s0: not taken
  s0 --> s1: taken
  s0 --> s0: not taken
```

The predicted direction changes only after two consecutive mispredictions. When the loop of Example 9.4.1 exits, the counter goes from 3 to 2 and still predicts taken, so the first prediction on the next entry of the loop is correct; once steady, each pass through the loop mispredicts only at the last iteration, an accuracy of $9/10$. For nested loops, the branch of the inner loop need not "learn" again at every iteration of the outer loop, and the effect is more pronounced. Another common 2-bit scheme jumps directly to the strong state of the other direction on a misprediction in a weak state (for example 01 becomes 11 on a taken branch), and it does equally well on this loop. Statistics show that 2-bit prediction reaches an accuracy of about $90\%$ on typical programs, while adding more bits to the counter gains very little.

### 9.4.4. The Branch Target Buffer

The BHT predicts only the direction; the target address can still be computed only after decode, so a taken branch loses at least one cycle. To decide the next PC already in the IF stage, one must know, while fetching, whether this is a branch instruction and what its target is.

**Definition 9.4.4 (Branch Target Buffer)** A small cache that is looked up with the current PC in the IF stage and that holds the addresses of branch instructions (as tags) together with their target addresses (usually also prediction bits) is called a **branch target buffer** (BTB).

It works as follows:

1. The IF stage looks up the BTB with PC. A hit means this is a branch instruction that has been taken before; if the prediction is taken, the next PC is the target address in the BTB; on a miss the next PC is PC $+ 4$.
2. After the branch instruction produces its result in EX, it is compared with the prediction: if correct, no cycle is lost; if wrong, the pipeline is flushed, fetch restarts from the correct address, and the BTB and prediction bits are updated.
3. The first time a taken branch is encountered, its address and target address are written into the BTB.

The BTB relies on the **locality** of programs: a branch instruction executed recently is likely to be executed again. To save capacity, the BTB keeps entries only for branch instructions and allocates no space for ordinary instructions. A BTB has tags and is more expensive than a BHT with prediction bits only; in real processors the two are often used together, the BHT predicting the direction and the BTB supplying the target.

The target of the function return instruction `jalr x0, 0(ra)` varies with the call site, and a BTB remembers only the last target, so its prediction is poor. Processors therefore keep a return address stack: when a call (`jal ra, f`) executes, the return address is pushed; on a return, the top of the stack is popped as the predicted target. The RISC-V specification stipulates that a `jal` or `jalr` that uses `x1` (`ra`) or `x5` as the link register is a call, and a `jalr` whose `rs1` is one of them is a return, so that the hardware can tell when to push and when to pop.

### 9.4.5. Modern Branch Predictors

The deeper the pipeline and the more instructions fetched per cycle, the greater the cost of a misprediction, and the 2-bit predictor is no longer enough. Modern predictors fall mainly into the following kinds:

- Correlating predictors: they look not only at the history of the branch itself but also at the global history of the last several branches (for example by XORing the global history with PC to index a table of counters), because branches in a program are often correlated, as in `if (a == 2) ...; if (b == 2) ...; if (a != b) ...`.
- Tournament predictors: they run a predictor based on local history and one based on global history at the same time, and a selector (itself a 2-bit counter) picks for each branch whichever has been more accurate recently.
- TAGE-style predictors: they use several tagged tables indexed by global histories of different lengths (lengths in geometric progression) and take the prediction given by the longest matching history. Predictors based on perceptrons (linear classifiers) are also used in some processors.

The branch predictors of modern high-performance processors typically reach an accuracy above $95\%$ on typical programs; the design of the predictors themselves belongs to a computer architecture course.

## 9.5. The Effect of Hazards on Performance

With hazards, the CPI of the pipeline equals the ideal 1 plus the average number of stall cycles per instruction:

$$
\mathrm{CPI} = 1 + \sum_k f_k \, p_k , \tag{9.1}
$$
where $f_k$ is the frequency of the $k$-th kind of stall event per instruction and $p_k$ is the number of cycles lost each time.

**Example 9.5.1** Reuse the instruction mix of Example 6.5.2 (`lw` $25\%$, `sw` $10\%$, arithmetic and logic $45\%$, branches $15\%$, jumps $5\%$) and the clock cycle of $250\,\mathrm{ps}$ from Example 8.4.1. Assume full forwarding; $40\%$ of `lw` are immediately followed by an instruction that uses the result; $60\%$ of branches are taken; both branches and jumps obtain their result in EX and lose 2 cycles.

Scheme 1: predict not taken.

$$
\mathrm{CPI} = 1 + \underbrace{0.25 \times 0.4 \times 1}_{\text{load-use}} + \underbrace{0.15 \times 0.6 \times 2}_{\text{branches}} + \underbrace{0.05 \times 2}_{\text{jumps}} = 1 + 0.10 + 0.18 + 0.10 = 1.38 ,
$$
so an instruction takes $1.38 \times 250 = 345\,\mathrm{ps}$ on average.

Scheme 2: dynamic prediction with a BHT and BTB, with a branch prediction accuracy of $90\%$ and all jump targets correctly predicted by the BTB and the return address stack:

$$
\mathrm{CPI} = 1 + 0.10 + 0.15 \times 0.1 \times 2 = 1.13 ,
$$
so an instruction takes $1.13 \times 250 \approx 283\,\mathrm{ps}$ on average.

Compared with the single-cycle processor ($740\,\mathrm{ps}$, Example 6.5.2) and the **multicycle processor** (about $1\,094\,\mathrm{ps}$, Example 7.8.1) under the same instruction mix, the two schemes are about 2.1 times and 2.6 times faster, respectively.

:::

**Example 9.5.2** Deepen the pipeline of Example 9.5.1 to 10 stages, shortening the clock cycle to $150\,\mathrm{ps}$, but now a load-use hazard stalls for 2 cycles, and branches resolve only in stage 6, so a misprediction loses 5 cycles.

- Dynamic prediction ($90\%$ accuracy): $\mathrm{CPI} = 1 + 0.25 \times 0.4 \times 2 + 0.15 \times 0.1 \times 5 = 1.275$, $1.275 \times 150 \approx 191\,\mathrm{ps}$ per instruction, about $48\%$ faster than the five-stage pipeline.
- Predict not taken: $\mathrm{CPI} = 1 + 0.2 + 0.15 \times 0.6 \times 5 + 0.05 \times 5 = 1.90$, $285\,\mathrm{ps}$ per instruction, only $21\%$ faster than Scheme 1 of the five-stage pipeline and slower than its Scheme 2.

:::

The deeper the pipeline, the greater the cost of hazards; deepening a pipeline must be accompanied by better branch prediction and more forwarding paths, which is one of the reasons the number of pipeline stages has an optimum ([4.10.8](/4.10.8#sec-8.3)).

## 9.6. Beyond the Five-Stage Pipeline

The CPI of a five-stage pipeline can be reduced at best to 1. There are two ways to improve performance further: deepen the pipeline and shorten the clock cycle (§9.5 has already shown its limits), or issue several instructions per cycle so that CPI is below 1 (more conveniently measured by the number of instructions completed per cycle, IPC). The latter is called multiple issue and comes in two kinds:

- Static multiple issue: the compiler packs instructions that can execute at the same time into an issue packet, the hardware issues one packet per cycle, and most hazard detection is left to the compiler. Very long instruction word (VLIW) processors belong to this kind, such as Intel's Itanium, and today they are used mainly as digital signal processors.
- Dynamic multiple issue: the hardware decides at run time which instructions to issue each cycle.

**Definition 9.6.1 (Superscalar)** A processor that can fetch, decode, and issue several instructions in each clock cycle, and in which the hardware checks hazards between instructions at run time and decides which instructions to issue together, is called a **superscalar** processor.

When several instructions are issued per cycle, there are more dependences between adjacent instructions, and simple in-order issue often stops all later instructions because one instruction is waiting for an operand. Dynamic scheduling lets independent instructions execute first:

**Definition 9.6.2 (Out-of-Order Execution)** Instructions are fetched and decoded in program order and enter reservation stations to wait for operands; as soon as the operands are ready they are sent to a functional unit for execution, not necessarily in program order; the results are first stored in the **reorder buffer** and then committed (written to the architectural registers and memory) in program order. This way of executing is called **out-of-order execution**, also called dynamic scheduling.

Several key techniques of out-of-order processors are:

- Register renaming (*register renaming*): the architectural registers named in instructions are mapped onto more physical registers, and every write is allocated a new physical register, which eliminates WAR and WAW hazards, the two kinds caused only by register names (Definition 9.2.1) and leaves only true RAW dependences.
- Speculative execution: together with branch prediction, instructions on the predicted path are executed before the branch outcome is determined; when the prediction is wrong, the results of these instructions in the **reorder buffer** are discarded.
- In-order commit: although instructions execute out of order, they change architectural state in program order, so that when an exception occurs, all instructions before the faulting one have completed and none after it have left any effect, and the exception is precise ([4.10.10](/4.10.10)).

Although speculative execution does not change architectural state, it leaves traces in microarchitectural state such as caches. The attacks announced in 2018, such as Spectre, exploit exactly this to read data that should not be accessible, and since then processors and operating systems have added corresponding protections.

Two examples: the ARM Cortex-A53 is an 8-stage, 2-issue, in-order pipeline, used in energy-conscious phone processors; the Intel Core i7 (the Nehalem architecture of 2008) is an out-of-order pipeline of about 14 stages issuing up to 4 instructions per cycle, which first translates x86 instructions into **micro-operations** and then processes them in an out-of-order core. Today's high-performance processors can decode 6 to 10 instructions per cycle, and reorder buffers have hundreds of entries. Yet the instructions in a program that can run in parallel are limited, single-core performance becomes ever harder to improve, and with the limit of the **power wall**, processors have turned to multiple cores ([4.10.1](/4.10.1)).

## Summary

| Hazard | Cause | Solution |
|---|---|---|
| Structural hazard | not enough resources: a single-ported memory, components that are not pipelined | stall; duplicate resources: separate instruction and data memories (L1 instruction/data caches), a register file with two reads and one write that writes first and then reads |
| Data hazard | RAW: a later instruction needs a result an earlier one has not yet written back; there are no WAR or WAW hazards in the five-stage pipeline | stall; forwarding (EX/MEM and MEM/WB to the ALU, the latest first, excluding `x0`); a load-use hazard must stall 1 cycle (detected in ID, hold PC and IF/ID, clear ID/EX); static scheduling by the compiler; dynamic scheduling in hardware |
| Control hazard | the direction and target of a branch are known only in EX | stall (loses 2 cycles); move the branch to ID (loses 1 cycle, needs new forwarding paths and stalls); predict not taken and flush; delayed branches (not used by RISC-V); dynamic prediction: BHT (1-bit, 2-bit saturating counters), BTB, return address stack, TAGE, etc. |

- Performance: $\mathrm{CPI} = 1 + \sum_k f_k p_k$ (Eq. (9.1)); in Example 9.5.1 CPI is 1.38 with predict-not-taken and 1.13 with dynamic prediction. The deeper the pipeline, the greater the cost of hazards.
- Beyond the five-stage pipeline: static multiple issue (VLIW) and dynamic multiple issue (superscalar); out-of-order execution eliminates WAR and WAW by register renaming and commits in order through the reorder buffer to preserve **precise exceptions**.

## Questions

1. The following instruction sequence executes in the five-stage pipeline with full forwarding. Point out all the data hazards and, for each, which forwarding path resolves it or how many cycles it must stall.

   ```asm
   lw   x5, 0(x10)
   add  x6, x5, x5
   sw   x6, 4(x10)
   addi x5, x6, 1
   ```

   **Answer** `add` depends on the `x5` of the immediately preceding `lw`, a load-use hazard; after a 1-cycle stall it is forwarded from MEM/WB to both inputs of the ALU (ForwardA $=$ ForwardB $= 01$). The rs2 of `sw` is the result `x6` of `add`, forwarded from EX/MEM (ForwardB $= 10$), and the forwarded value goes into EX/MEM as the data to store. The `x6` of `addi` comes from the `add` two instructions earlier and is forwarded from MEM/WB (ForwardA $= 01$). `addi` writes `x5` and `lw` also writes `x5`, a WAW relation, and `add` reads `x5` while `addi` writes `x5`, a WAR relation, but in the five-stage pipeline neither causes a hazard. There is 1 stall cycle in all, and the 4 instructions take $4 + 4 + 1 = 9$ cycles.

2. Why does the forwarding condition for the MEM hazard include the term "the EX hazard does not hold"? If it is removed, which program goes wrong?

   **Answer** When the instructions in EX/MEM and MEM/WB write the same register and the instruction in EX reads that register, the latest value must be used, namely the result of the previous instruction in EX/MEM. If the term is removed, both sets of conditions hold at once, and the one assigned later, ForwardA $= 01$, overrides $10$ (depending on the implementation), so the instruction in EX gets the old value from two instructions earlier. For example, with three consecutive instructions `add x1, x1, x2`, `add x1, x1, x3`, `add x1, x1, x4`, the third gets the result of the first, and the sum is missing `x3`.

3. If there were no forwarding at all and the register file could not write first and then read, how many cycles would the 5 instructions of Example 9.2.1 take? And with forwarding?

   **Answer** Without forwarding, `sub` can read `x5` in ID only one cycle after the WB of `add` (cycle 6), stalling 3 cycles; the later `and`, `or`, and `xor` are delayed with it, but when they read `x5`, `add` has long since written back, so they need no further stall. The total is $4 + 5 + 3 = 12$ cycles. With forwarding there is no stall, and $4 + 5 = 9$ cycles are needed.

4. A branch behaves as follows over 1000 executions: taken 999 times, then not taken once (a loop of 1000 iterations). If this loop is itself executed 100 times, compute the accuracy of the 1-bit predictor and of the 2-bit saturating counter (ignoring warm-up in the first pass).

   **Answer** Each pass has 1000 executions. 1-bit prediction: the first execution of each pass (the previous pass's last execution set the bit to not taken) and the last execution are wrong, an accuracy of $998/1000 = 99.8\%$. 2-bit counter: on exit it drops from 3 to 2, so the first execution of the next pass is still predicted taken and is correct, only the last is wrong, an accuracy of $999/1000 = 99.9\%$. For loops with many iterations the two differ very little; for a short loop with only 10 iterations like Example 9.4.1, the difference is noticeable ($80\%$ against $90\%$).

5. Some branches alternate: taken, not taken, taken, not taken, and so on (as in `for (i = 0; i < n; i++) if (i % 2) ...`). What accuracy do the 1-bit predictor and the 2-bit saturating counter achieve on it? What kind of predictor can predict it well?

   **Answer** The 1-bit predictor always predicts the previous direction, and the direction changes every time, so its accuracy is 0. A 2-bit saturating counter that starts at 0 oscillates between 0 and 1 (taken $+1$, not taken $-1$), always predicting not taken, an accuracy of $50\%$; starting from other states it also ends up oscillating between two adjacent states, with an accuracy of $50\%$. Such a branch needs to exploit history patterns: index the counter by the branch's own last few directions (local history) or by the directions of the last several branches (global history); for example, use one counter when the history is "last taken" and another when it is "last not taken", and the two counters learn "not taken" and "taken" respectively, giving an accuracy near $100\%$. This is exactly the idea of correlating predictors.

6. Suppose the branch is decided in ID (losing 1 cycle), but if the operand needed by the comparator is produced by the immediately preceding ALU instruction there is a 1-cycle stall, and if by the immediately preceding load, a 2-cycle stall. Under the conditions of Example 9.5.1, and assuming that $30\%$ of branches immediately follow an ALU instruction that produces their operand and $10\%$ immediately follow a load, what is the CPI with predict-not-taken? Is it worthwhile compared with deciding in EX (losing 2 cycles)?

   **Answer** After moving the branch to ID: the loss from taken branches is $0.15 \times 0.6 \times 1 = 0.09$; the data hazards of the comparator cost $0.15 \times (0.3 \times 1 + 0.1 \times 2) = 0.075$; jumps are counted as 1 cycle (`jal` can compute its target in ID, and `jalr`, if also completed in ID, needs the same forwarding; here it is estimated at 1 cycle), giving $0.05$; the load-use cost is still $0.10$. $\mathrm{CPI} = 1 + 0.10 + 0.09 + 0.075 + 0.05 = 1.315$, about $5\%$ lower than the 1.38 of deciding in EX. Whether it is worthwhile also depends on whether the clock cycle increases once the ID stage becomes longer: in Example 8.4.1 the ID stage is exactly $250\,\mathrm{ps}$, so the cycle is unchanged and it pays off; if ID becomes the slowest stage, even a $5\%$ increase in the cycle cancels the gain. With a good dynamic predictor, this improvement matters even less.
