---
title: Pipelined Processors
description: The principle of pipelining (the laundry analogy, prerequisites, and properties) and the overlapped execution of instructions; connection diagrams, space-time diagrams, and classification of pipelines; throughput, speedup, and efficiency, number of stages and register overhead; the RISC-V five-stage pipeline built by cutting the single-cycle datapath, pipeline registers, and step-by-step execution of lw; how the instruction set suits pipelining; control signals carried along the pipeline; an introduction to pipeline hazards.
source_hash: a9e32fa89261
---

The single-cycle processor ([4.10.6](/4.10.6)) executes one instruction per cycle, and in the **multicycle processor** ([4.10.7](/4.10.7)) only one step is active at any moment: in both, the components sit idle most of the time. A pipeline lets different steps of several instructions proceed at the same time: while the first instruction accesses memory, the second executes, the third decodes, and the fourth is fetched. It does not shorten the execution time of any one instruction, but it lets the processor complete one instruction every cycle, and it is the most basic means by which modern processors raise performance. This chapter first discusses the general principle of pipelining and its performance measures, then cuts the single-cycle datapath of [4.10.6](/4.10.6) into the five-stage RISC-V pipeline, and finally points out the three kinds of problems that overlapped execution brings. These problems are collectively called **pipeline hazards**; their detection and resolution are the subject of the next chapter, [4.10.9](/4.10.9), and exceptions in a pipeline are discussed in [4.10.10](/4.10.10).

## 8.1. Principle of Pipelining

### 8.1.1. The Laundry Analogy

Four people, A, B, C, and D, each have a load of clothes to wash, dry, iron, and fold, and each step takes 30 minutes. If one person finishes all four steps before the next starts, the four loads take $4 \times 4 \times 30\ \text{minutes} = 8\ \text{hours}$. If B starts using the washer as soon as A's clothes go into the dryer, so that every machine works for someone in every 30-minute slot, then the first load is finished after 2 hours and thereafter one load every 30 minutes, for a total of $(4 + 3) \times 30\ \text{minutes} = 3.5\ \text{hours}$.

Overlapping tasks in this way requires several prerequisites:

- a task can be decomposed into several steps, each using a different resource (washer, dryer, iron, table);
- every task has the same order of steps;
- tasks are independent of one another, with no dependences.

Its properties are:

- it does not shorten the latency of a single task (each load still takes 2 hours) but raises the throughput of the whole system;
- several tasks proceed at the same time, each occupying a different resource;
- the ideal speedup equals the number of steps;
- the beat is set by the slowest step, and unequal step times lower efficiency;
- the filling at the start and the draining at the end also lower efficiency;
- dependences between tasks or contention for resources make the pipeline stall.

### 8.1.2. The Instruction Pipeline

**Definition 8.1.1 (Instruction Pipeline)** Decomposing a repetitive process into several subprocesses, each carried out by a dedicated functional unit and overlapped in time with the others, is called **pipelining**; each subprocess is called a **pipeline stage**. Processing the execution of instructions in a pipelined fashion, so that the processor executes several instructions in an overlapped manner, is called an **instruction pipeline**.

There are two ways to increase parallelism inside a processor: spatial parallelism, that is, providing several independent components that work at the same time; and temporal parallelism, that is, pipelining. A pipeline needs only a small amount of extra hardware (the registers between stages) to speed up computation several times over, and it is a parallel technique used everywhere in computers. Besides instruction pipelines, components in the arithmetic unit (such as floating-point adders and multipliers) can also be pipelined, and several processors can be chained into a pipeline through memory.

**Example 8.1.1** Suppose the execution of an instruction is divided into three phases, fetch, analyze, and execute, each taking time $t$. Executing $n$ instructions:

| Execution mode | Arrangement | Total time |
|---|---|---|
| sequential | the next instruction is fetched only after all three phases of one instruction are done | $3nt$ |
| overlap once | the execution of instruction $k$ overlaps the fetch of instruction $k+1$ | $(1 + 2n)t$ |
| overlap twice | the execution of instruction $k$, the analysis of instruction $k+1$, and the fetch of instruction $k+2$ proceed together | $(n + 2)t$ |

With overlap once, the first instruction takes $3t$ and one instruction completes every $2t$ thereafter, $3t + 2(n-1)t = (2n+1)t$ in all; with overlap twice, one completes every $t$ thereafter, $3t + (n-1)t = (n+2)t$ in all. Overlapping twice is a three-stage instruction pipeline: for large $n$ it is nearly 3 times faster than sequential execution.

## 8.2. Representing and Classifying Pipelines

### 8.2.1. Connection Diagrams and Space-Time Diagrams

Each stage of a pipeline performs part of one instruction, and different stages perform different parts of different instructions in parallel; instructions enter at one end, are processed by each stage in turn, and leave at the other end. There are two ways to represent a pipeline. A connection diagram connects the stages in order and marks the time of each:

```mermaid
flowchart LR
  in1([in]) --> F["fetch instruction<br/>Δt₁"] --> D["decode<br/>Δt₂"] --> E["execute<br/>Δt₃"] --> W["store result<br/>Δt₄"] --> out1([out])
  in2([in]) --> A1["compare exponents<br/>Δt₁"] --> A2["align<br/>Δt₂"] --> A3["add mantissas<br/>Δt₃"] --> A4["normalize<br/>Δt₄"] --> out2([out])
```

The upper one is a 4-stage instruction pipeline, and the lower is a 4-stage floating-point adder pipeline (for the steps of floating-point addition see [4.10.5](/4.10.5)).

**Definition 8.2.1 (Space-Time Diagram)** A diagram whose horizontal axis is time and whose vertical axis is the stages of the pipeline (or the tasks entering it), with each cell marked by which task each stage is processing at each moment (or which stage each task is in), is called the **space-time diagram** of the pipeline.

The space-time diagram of a 5-stage instruction pipeline executing 5 instructions follows (the numbers in the cells are instruction numbers):

| Stage \ Cycle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| WB | | | | | 1 | 2 | 3 | 4 | 5 |
| MEM | | | | 1 | 2 | 3 | 4 | 5 | |
| EX | | | 1 | 2 | 3 | 4 | 5 | | |
| ID | | 1 | 2 | 3 | 4 | 5 | | | |
| IF | 1 | 2 | 3 | 4 | 5 | | | | |

Replacing the vertical axis by instructions gives another common way of drawing it, which is more convenient for analyzing the relations between instructions and is the one the next chapter mostly uses:

| Instruction \ Cycle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $i$ | IF | ID | EX | MEM | WB | | | | |
| $i+1$ | | IF | ID | EX | MEM | WB | | | |
| $i+2$ | | | IF | ID | EX | MEM | WB | | |
| $i+3$ | | | | IF | ID | EX | MEM | WB | |
| $i+4$ | | | | | IF | ID | EX | MEM | WB |

Cycles 1 to 4 are the filling phase; from cycle 5 the pipeline is full, with 5 instructions executing in different stages in each cycle and one completing; cycles 6 to 9, after the last instruction has entered, are the draining phase.

### 8.2.2. Characteristics of Pipelines

- Each stage has a dedicated functional unit; after each stage there is a buffer register (pipeline register, latch) that holds the result of that stage for the next one.
- The times of the stages should be as equal as possible, otherwise a shorter stage must wait for a longer one, causing blocking and interruptions in the flow; the clock cycle of a pipeline cannot be shorter than the slowest stage (plus the register overhead).
- A pipeline is efficient only when tasks of the same kind are fed in continuously.
- A pipeline has a filling time (the time for the first task from entering to leaving) and a draining time (the time for the last task from entering to leaving).

### 8.2.3. Classification of Pipelines

| Basis of classification | Class | Description |
|---|---|---|
| Level of processing | unit level (arithmetic pipeline) | a pipeline inside the arithmetic unit, such as a floating-point adder |
| | processor level (instruction pipeline) | the interpretation of instructions is divided into stages and overlapped |
| | interprocessor level (macropipeline) | two or more processors are chained through memory, each completing part of the task |
| Function | unifunction, multifunction | the stages of a multifunction pipeline can be connected in different ways to perform different operations |
| Use of multifunction pipelines | static, dynamic | a static pipeline can be connected in only one function at a time; a dynamic pipeline lets tasks of different functions flow through it at the same time |
| Connection of stages | linear, nonlinear | a nonlinear pipeline has feedback or feedforward connections, and a task may pass through the same stage several times |
| Order in which tasks leave | in-order, out-of-order | an out-of-order pipeline lets later-entering tasks leave first ([4.10.9](/4.10.9)) |

The RISC-V five-stage pipeline discussed here is a processor-level, linear, in-order instruction pipeline.

## 8.3. Performance of Pipelines

The main measures of pipeline performance are **throughput**, speedup, and efficiency. Consider a linear pipeline of $k$ stages, each taking time $\Delta t$ (already including the overhead of the registers between stages), fed with $n$ tasks in succession. From the space-time diagram, the first task takes $k\Delta t$ to leave, and thereafter one leaves every $\Delta t$, so the total time is

$$
T_k = (k + n - 1)\Delta t .
$$

Throughput is the number of tasks completed per unit time:

$$
\mathrm{TP} = \frac{n}{(k + n - 1)\Delta t}, \qquad \lim_{n \to \infty} \mathrm{TP} = \frac{1}{\Delta t} . \tag{8.1}
$$

**Definition 8.3.1 (Speedup)** The ratio of the execution time of the same set of tasks without an improvement to the execution time with it is called the **speedup** of that improvement. For a pipeline, the speedup is the ratio of the time of sequential execution to that of pipelined execution.

Sequential execution of $n$ tasks takes $nk\Delta t$, so the speedup of a $k$-stage pipeline is

$$
S = \frac{nk\Delta t}{(k + n - 1)\Delta t} = \frac{nk}{k + n - 1}, \qquad \lim_{n \to \infty} S = k . \tag{8.2}
$$

The efficiency of a pipeline is the average utilization of the stages, that is, the ratio of the area of the space-time diagram occupied by tasks to the total area:

$$
E = \frac{nk\Delta t}{k \cdot (k + n - 1)\Delta t} = \frac{n}{k + n - 1} = \frac{S}{k} = \mathrm{TP} \cdot \Delta t . \tag{8.3}
$$

When the stage times are unequal, let the time of stage $i$ be $\Delta t_i$; the beat of the pipeline is that of the slowest stage, $\Delta t_{\max}$:

$$
T_k = \sum_{i=1}^{k} \Delta t_i + (n - 1)\Delta t_{\max} . \tag{8.4}
$$

The slowest stage is then called the bottleneck stage.

**Example 8.3.1** A 4-stage floating-point addition pipeline has stage times of $100$, $100$, $200$, and $100\,\mathrm{ps}$, and performs 10 additions in succession. Sequential execution takes $10 \times 500 = 5\,000\,\mathrm{ps}$; by Eq. (8.4), pipelined execution takes $500 + 9 \times 200 = 2\,300\,\mathrm{ps}$. The throughput is $\mathrm{TP} = 10 / 2\,300\,\mathrm{ps} \approx 4.35 \times 10^{9}$ operations per second, the speedup is $S = 5\,000 / 2\,300 \approx 2.17$, and the efficiency is

$$
E = \frac{10 \times 500}{4 \times 2\,300} \approx 54\% .
$$

Splitting the bottleneck stage into two $100\,\mathrm{ps}$ stages gives a pipeline of 5 stages of $100\,\mathrm{ps}$ each, with a total time of $(5 + 9) \times 100 = 1\,400\,\mathrm{ps}$, a speedup of $5\,000/1\,400 \approx 3.57$, and an efficiency of $5\,000 / (5 \times 1\,400) \approx 71\%$. One can also duplicate the component of the bottleneck stage and let adjacent tasks use the two copies in turn, with the same effect.

:::

The more stages, the larger the ideal speedup, but the overhead of the registers between stages becomes more and more significant. Let the combinational-logic delay of the whole task be $t$, and the overhead of each pipeline register be $d = t_{\mathrm{pcq}} + t_{\mathrm{su}}$ (with an allowance for clock skew to be added, [4.9.7](/4.9.7#sec-7.6.2)); dividing the logic evenly into $k$ stages gives a clock cycle of $t/k + d$: the throughput approaches $1/d$ as $k$ grows, while the latency of a single task, $t + kd$, increases linearly with $k$.

**Example 8.3.2** The combinational logic totals $300\,\mathrm{ps}$ and the register overhead is $20\,\mathrm{ps}$:

| Stages | Clock cycle | Throughput | Latency of one instruction | Register overhead as a fraction of the cycle |
|---|---|---|---|---|
| 1 | $300 + 20 = 320\,\mathrm{ps}$ | $3.13$ GIPS | $320\,\mathrm{ps}$ | $6.25\%$ |
| 3 | $100 + 20 = 120\,\mathrm{ps}$ | $8.33$ GIPS | $360\,\mathrm{ps}$ | $16.7\%$ |
| 6 | $50 + 20 = 70\,\mathrm{ps}$ | $14.3$ GIPS | $420\,\mathrm{ps}$ | $28.6\%$ |

GIPS is billions of instructions per second. From 1 stage to 6 stages, the throughput rises to 4.57 times, not 6 times.

:::

Moreover, the more stages there are, the more **stall** cycles the hazards of the next chapter cause, and the greater the power consumption of the clock and registers, so the number of pipeline stages has an optimum. In 2004 the Pentium 4 (Prescott) used a 31-stage pipeline, and since then high-performance processors have returned to about 10 to 20 stages.

## 8.4. The RISC-V Five-Stage Pipeline

### 8.4.1. Cutting the Single-Cycle Datapath

The execution of a RISC-V instruction is divided into five steps, each using different resources:

| Stage | Work | Resources used |
|---|---|---|
| IF | fetch the instruction, compute PC $+ 4$ | PC, instruction memory, adder |
| ID | decode, read registers, generate the immediate | register file (read ports), control unit, immediate generator |
| EX | operate, compute the memory address or branch target, compare the branch condition | ALU, branch comparator |
| MEM | read or write data memory | data memory |
| WB | write back the result | register file (write port) |

Although the multicycle processor has already divided execution into steps, it is not suitable for turning directly into a pipeline: its steps contend frequently for the same resources, the memory both fetches instructions and reads and writes data, the ALU both computes PC $+ 4$ and performs operations, and overlapped execution would cause conflicts in every cycle. The single-cycle datapath is just the opposite: it provides separate components for each step (separate instruction and data memories, a separate PC adder), and data flows from left to right through the five regions IF, ID, EX, MEM, and WB. Cutting between these five regions and inserting registers gives a pipeline.

Only in two places does data in the datapath flow from right to left: the WB stage writes the result back to the register file in the ID stage, and the EX stage sends the branch target back to the PC in the IF stage. It is exactly these two backward flows that cause the **data hazards** and **control hazards** of the next chapter.

**Example 8.4.1** Reuse the delays of Example 6.5.1 ($t_{\mathrm{pcq}} = 30$, memory $200$, register-file read $100$, multiplexer $20$, ALU $150$, comparator $80$, $t_{\mathrm{su}} = 20$, in $\mathrm{ps}$) to compute the clock cycle of the five-stage pipeline. The longest path of each stage is:

| Stage | Path | Delay |
|---|---|---|
| IF | PC → instruction memory → IF/ID | $30 + 200 + 20 = 250\,\mathrm{ps}$ |
| ID | IF/ID → register file → ID/EX | $30 + 100 + 20 = 150\,\mathrm{ps}$ |
| EX | ID/EX → BSel → ALU → EX/MEM | $30 + 20 + 150 + 20 = 220\,\mathrm{ps}$ |
| MEM | EX/MEM → data memory → MEM/WB | $30 + 200 + 20 = 250\,\mathrm{ps}$ |
| WB | MEM/WB → WBSel → register file | $30 + 20 + 20 = 70\,\mathrm{ps}$ |

The clock cycle is $T_{\mathrm{c}} = 250\,\mathrm{ps}$, set by the two memories. Ideally one instruction completes per cycle, so an instruction takes $250\,\mathrm{ps}$ on average, $740/250 \approx 2.96$ times faster than the single-cycle processor ($740\,\mathrm{ps}$, Example 6.5.1), not 5 times: first, the stages are unbalanced (WB needs only $70\,\mathrm{ps}$), and second, every stage has a register overhead of $50\,\mathrm{ps}$. An instruction needs $5 \times 250 = 1\,250\,\mathrm{ps}$ from fetch to write back, longer than in the single-cycle processor.

:::

![Executing the three instructions lw, sw, and add: the single-cycle processor takes 740 ps per instruction; the multicycle processor has a cycle of 270 ps, and the three instructions take 5, 4, and 4 cycles; the five-stage pipeline has a cycle of 250 ps and starts one instruction per cycle](./plots/execution-modes.py)

### 8.4.2. Pipeline Registers

**Definition 8.4.1 (Pipeline Register)** A register inserted between two adjacent stages of a pipeline, which at every clock edge latches all the data and control information produced by the earlier stage and supplies it to the later stage in the next cycle, is called a **pipeline register** (inter-stage register); it is named after the stages on its two sides: IF/ID, ID/EX, EX/MEM, and MEM/WB.

The following principles apply in designing pipeline registers:

- Everything that must be kept for the same instruction between two adjacent cycles (data and control signals) is put in the pipeline registers, because there is nowhere else to keep it;
- At any moment each instruction is active in only one stage, and any operation of it takes place between a pair of pipeline registers;
- The multiplexer that selects the next PC is placed in the IF stage, which guarantees that only one stage writes PC; otherwise, when a branch is taken, two instructions in the pipeline might try to modify PC from different stages at the same time;
- Information that later stages need must be passed down stage by stage and cannot be taken from an earlier pipeline register, because there the information is already that of a later instruction.

The main contents of the pipeline registers are as follows (the numbers of rs1 and rs2 in ID/EX are needed for the **forwarding** of the next chapter):

| Register | Data | Control information |
|---|---|---|
| IF/ID | instruction inst, PC, PC $+ 4$ | — |
| ID/EX | PC, PC $+ 4$, values of rs1 and rs2, immediate, numbers of rs1, rs2, and rd, funct3 | control signals for the EX, MEM, and WB stages |
| EX/MEM | ALU result, value of rs2 (the data for a store), PC $+ 4$, rd | control signals for the MEM and WB stages |
| MEM/WB | data read from memory, ALU result, PC $+ 4$, rd | control signals for the WB stage |

There is no pipeline register after the WB stage: WB writes the result into the register file, which is a state component of the ID stage. PC itself can be regarded as the pipeline register before the IF stage.

![The RV32I five-stage pipeline datapath: the four pipeline registers IF/ID, ID/EX, EX/MEM, and MEM/WB divide the datapath into five stages; control signals are generated in the ID stage and travel to the right with the instruction; the destination register number rd travels with the instruction to the WB stage and is then sent back to the register file; the paths by which jal and jalr write back PC + 4 are omitted from the figure](./plots/pipeline-datapath.py)

### 8.4.3. Step-by-Step Execution of lw

Take `lw x5, 8(x6)` as an example and trace what it does in each stage and which pipeline registers it writes ("read" means used in the combinational logic of this stage, "write" means written at the clock edge at the end of this stage):

| Stage | Work | Read | Write |
|---|---|---|---|
| IF | read the instruction memory with PC; PC $\gets$ PC $+ 4$ | PC | IF/ID: inst, PC $+ 4$ |
| ID | read $R[\mathrm{x6}]$; generate the immediate 8; the control unit decodes | IF/ID | ID/EX: $R[\mathrm{x6}]$, imm $= 8$, rd $= 5$, control signals |
| EX | the ALU computes $R[\mathrm{x6}] + 8$ | ID/EX | EX/MEM: address, rd, control signals for MEM and WB |
| MEM | read the data memory | EX/MEM | MEM/WB: the data read, rd, control signals for WB |
| WB | write the data into $R[\mathrm{rd}]$ | MEM/WB | register file |

For the sequential components, in one cycle the left half is being written and the right half is being read: the IF stage reads PC and writes IF/ID at the end of the stage; the ID stage reads IF/ID and writes ID/EX at the end of the stage, and so on.

When the WB stage writes a register, which register is written must be determined by the rd in MEM/WB. By the time `lw` reaches WB, IF/ID already holds the fourth instruction after it; if the rd field of the instruction in IF/ID were used directly as the write address, the data would be written to another register. So rd must travel with the data through ID/EX and EX/MEM to MEM/WB. Likewise, the data that `sw` is to write to memory (the value of rs2) is read in the ID stage, must be passed through ID/EX to EX/MEM, and is used in the MEM stage.

**Example 8.4.2** In designing a pipeline, one can work backward from the last stage to consider the signals each stage needs, so as not to miss any. Take `addi`:

- WB: to write the ALU result back to a register, it needs the write enable (obtained by decoding in ID), the write data (the ALU result of EX), and the write address rd (taken from the instruction in ID), all brought from MEM/WB to the write port of the register file;
- MEM: it does not access memory and needs only the "do not access memory" control signal (given in ID), and passes on unchanged the information WB needs; `lw` and `sw` need the read/write enable, address, and write data in this stage;
- EX: it needs the value of rs1, the immediate (generated in ID), the ALU operation type, and the select signal "take the immediate as the second operand" (given in ID), and produces the ALU result that WB will use;
- ID: it decodes all instructions, produces all the control signals above, and reads the register file;
- IF: it reads the instruction memory and updates PC. Since branches and jumps also modify PC, it is best to make the multiplexer that selects the next PC a separate module, with the source selected by a control signal.

The fields each pipeline register must hold are then clear at a glance.

:::

## 8.5. How the Instruction Set Suits Pipelining

The RISC-V instruction set was designed with pipelining in mind from the start ([4.10.2](/4.10.2)), which shows in several ways:

- Fixed-length instruction words. All base instructions are 32 bits, so the IF stage fetches one word per cycle and knows without decoding that the next instruction is at PC $+ 4$. x86 instructions are 1 to 15 bytes long, and the instruction boundaries must be determined before decoding, so modern x86 processors add predecoding and length decoding after fetch and then translate the instructions into fixed-length **micro-operations** that enter the pipeline. The compressed extension (C) of RISC-V introduces 16-bit instructions, but the length is given directly by the lowest two bits and is still easy to handle.
- Regular instruction formats. rs1, rs2, and rd are at fixed positions in all formats, so the ID stage can read the register file while decoding; the sign bit of the immediate is always at inst[31] ([4.10.6](/4.10.6#sec-6.3.8)).
- Only loads and stores access memory. The memory address is computed in the EX stage and the access follows immediately in the MEM stage; the operations of other instructions do not need to compute a memory address first. If, as in x86, arithmetic instructions could use memory operands directly, more stages would be needed for "compute address, access memory, operate".
- Operands in memory obey **data alignment**. One access obtains a complete word, so the MEM stage needs only one cycle.

In addition, RISC-V has no condition codes ([4.10.5](/4.10.5)); branches compare two registers directly, which reduces implicit dependences between instructions through flag bits; and it has no **delayed branch** ([4.10.9](/4.10.9)), so the structure of the pipeline is not exposed to software.

## 8.6. Control of the Pipeline

Every component of a pipeline needs control signals, but at any moment the components are executing different instructions. The solution is to let the control signals flow through the pipeline like data: the control unit produces all the control signals at once in the ID stage and stores them in ID/EX; in every cycle each stage uses its own signals and passes the rest to the next stage. The signals of the EX stage are thus used 1 cycle after they are produced, those of MEM 2 cycles after, and those of WB 3 cycles after, and every signal always reaches the right component at the right time. Using the signal names of [4.10.6](/4.10.6#sec-6.4.1):

| Stage that uses it | Control signals | Stored in |
|---|---|---|
| ID | ImmSel | decoded directly from the instruction in IF/ID, need not be stored |
| EX | ASel, BSel, ALUSel, BrUn, and the flags "is a branch" and "is a jump" | ID/EX |
| MEM | MemRW | ID/EX → EX/MEM |
| WB | WBSel, RegWEn | ID/EX → EX/MEM → MEM/WB |
| IF | PCSel | produced from the comparison result of the EX stage and the branch and jump flags, sent directly back to the IF stage |

Whether a branch is taken is decided in the EX stage by the comparator outputs BrEq and BrLt together with funct3 (in the single-cycle processor this step is done in the controller), and the targets of `jal` and `jalr` are also computed by the ALU in the EX stage; PCSel is produced in the EX stage and controls the multiplexer of the IF stage.

Besides the clock, a pipeline register needs two more control inputs, which the next chapter uses in handling hazards: stall, which keeps the old value in the next cycle and ignores the input; and *bubble*, which is cleared in the next cycle, equivalent to inserting a do-nothing instruction in this stage. Control signals with all write enables $0$ are a no-operation instruction, so clearing suffices. Written in **SystemVerilog** as a parameterized module, with ID/EX represented by a struct:

```systemverilog
// A pipeline register with stall (hold its value) and bubble (become a nop) controls.
module pipe_reg #(
  parameter type T = logic [31:0]
) (
  input  logic clk, rst, stall, bubble,
  input  T     d,
  output T     q
);
  always_ff @(posedge clk)
    if (rst || bubble) q <= '0;      // all-zero control signals: no state is written
    else if (!stall)   q <= d;
endmodule

typedef struct packed {
  logic [31:0] pc, pc_plus4, rs1_val, rs2_val, imm;
  logic [4:0]  rs1, rs2, rd;
  logic [2:0]  funct3;
  // EX stage
  logic        a_sel, b_sel, br_un, is_branch, is_jump;
  alu_pkg::alu_op_t alu_sel;
  // MEM and WB stages
  logic        mem_rw, reg_wen;
  logic [1:0]  wb_sel;
} id_ex_t;

// usage:  pipe_reg #(.T(id_ex_t)) u_id_ex (.clk, .rst, .stall(stall_ex), .bubble(bubble_ex),
//                                          .d(id_ex_next), .q(id_ex));
```

When stall and bubble are set together, bubble takes precedence. The control unit produces these two signals for each pipeline register from the result of hazard detection, and their values can be determined by imagining the space-time diagram.

## 8.7. An Introduction to Pipeline Hazards

An ideal pipeline starts a new instruction every cycle, but a real pipeline is not so simple: it must guarantee that overlapped instructions do not use the same resource in the same cycle, and that every instruction gets correct operands and the correct address of the next instruction. The following three situations all break the ideal flow:

- Resource conflicts: if instructions and data are in the same memory, then in the cycle in which `lw` reads data in the MEM stage, the third instruction after it must fetch an instruction in the IF stage; the register file must be read by the ID stage and written by the WB stage in the same cycle.
- Data conflicts: `add x5, x6, x7` writes its result to `x5` only in the WB stage (cycle 5), but the immediately following `sub x8, x5, x9` reads `x5` in the ID stage already in cycle 3, and reads the old value.
- Problems with the branch address: a branch instruction knows whether to branch and where to only in the EX stage, but before that the IF stage has already fetched the next two instructions; which one should be fetched next?

These three situations are called **structural hazards**, data hazards, and control hazards respectively, and are collectively called pipeline hazards (also called conflicts). They are the main obstacles of pipelining: mishandled, they reduce performance or even make the program produce wrong results. The next chapter, [4.10.9](/4.10.9), discusses how to detect and resolve them: adding resources, stalling, forwarding, **branch prediction**, and pipeline **flush**.

## Summary

| Topic | Key points |
|---|---|
| Principle | divide a repetitive process into stages and overlap them; the latency of a single task is not shortened, the throughput is raised; prerequisites: divisible into stages, stages use different resources, same order of steps, independent tasks |
| Representation | connection diagram; space-time diagram (stage versus time, or instruction versus time); filling and draining |
| Classification | unit level, processor level, interprocessor level; unifunction or multifunction, static or dynamic, linear or nonlinear, in-order or out-of-order |
| Performance | $T_k = (k + n - 1)\Delta t$; $\mathrm{TP} = n/T_k \to 1/\Delta t$; $S = nk/(k+n-1) \to k$; $E = S/k$; the beat is set by the bottleneck stage, and register overhead limits the number of stages |
| Five-stage pipeline | IF, ID, EX, MEM, WB; cut from the single-cycle datapath; clock cycle 250 ps (Example 8.4.1), ideal speedup 2.96 |
| Pipeline registers | IF/ID, ID/EX, EX/MEM, and MEM/WB hold all data and control information that crosses a cycle; rd travels with the instruction to WB |
| Fit of the instruction set | fixed length, regular formats, only load/store access memory, aligned data |
| Control | control signals are produced in the ID stage and travel along the pipeline; stall and bubble of the pipeline registers |
| Hazards | three kinds of problems, resources, data, and branch address, see [4.10.9](/4.10.9) |

## Questions

1. In the laundry example, if washing takes 30 minutes, drying 40 minutes, ironing 20 minutes, and folding 30 minutes, how long do the four loads take in a pipeline? What determines the throughput?

   **Answer** The beat is set by the slowest step, drying. By Eq. (8.4), $T = (30 + 40 + 20 + 30) + 3 \times 40 = 240$ minutes, that is, 4 hours; sequential processing needs $4 \times 120 = 480$ minutes, a speedup of 2. Once steady, one load is finished every 40 minutes, a throughput of 1.5 loads per hour, independent of the lengths of the other steps; to raise the throughput, one must shorten or split the drying, or add a dryer.

2. A 5-stage pipeline has stage times that are all $\Delta t$. To reach an efficiency of $90\%$, at least how many tasks must be fed in continuously? What is the speedup?

   **Answer** By Eq. (8.3), $E = n/(n + 4) \ge 0.9$, which gives $n \ge 36$. For $n = 36$, $S = 36 \times 5 / 40 = 4.5$ and $E = S/5 = 0.9$.

3. In Example 8.3.2, with a register overhead of $20\,\mathrm{ps}$, into how many stages must the $300\,\mathrm{ps}$ of logic be divided for the throughput to reach 8 times that of 1 stage?

   **Answer** The ratio of throughputs is $\frac{320}{300/k + 20} \ge 8$, that is, $300/k + 20 \le 40$, so $k \ge 15$. The cycle is then $40\,\mathrm{ps}$, and the register overhead accounts for half of it; the upper limit of throughput is $1/20\,\mathrm{ps} = 50$ GIPS, 16 times that of 1 stage, which cannot be reached however many stages are used.

4. Why must a five-stage pipeline have separate instruction and data memories (or separate instruction and data caches), while for the single-cycle processor this requirement is only for simplicity?

   **Answer** The single-cycle processor both fetches an instruction and accesses memory in one cycle, which a dual-ported memory could equally well implement; separating the two is only to let each component be used once per cycle. In a pipeline, the MEM stage of `lw` and `sw` and the IF stage of the third instruction after them are always in the same cycle, and with only a single-ported memory every memory access makes instruction fetch stall for one cycle, so CPI increases by at least the fraction of memory-access instructions (Example 9.1.1 of the next chapter). So the first-level **cache** of a pipelined processor is almost always split into an instruction cache and a data cache.

5. If the rd used to write back to the register file were taken directly from the instruction in IF/ID, what would go wrong in the following program?

   ```asm
   lw   x5, 0(x10)
   addi x6, x0, 1
   addi x7, x0, 2
   addi x8, x0, 3
   addi x9, x0, 4
   ```

   **Answer** When `lw` enters WB in cycle 5, IF/ID holds the `addi x8, x0, 3` fetched in cycle 4, so the data read from memory is written into `x8` instead of `x5`; and then the result of every `addi` would also be written to the rd of the fourth instruction after it (the value 1 for `x6` goes to the destination register of the fourth instruction after it, and so on), and the program is completely garbled. rd must travel with the instruction through ID/EX and EX/MEM to MEM/WB.

6. Compare the single-cycle, multicycle, and five-stage pipelined processors in the following respects (using the data of Examples 6.5.1, 7.8.1, and 8.4.1, ignoring hazards): clock cycle, CPI, average time per instruction, latency of one instruction, and the memories and adders needed.

   **Answer**

   | | Single-cycle | Multicycle | Five-stage pipeline |
   |---|---|---|---|
   | Clock cycle | $740\,\mathrm{ps}$ | $270\,\mathrm{ps}$ | $250\,\mathrm{ps}$ |
   | CPI | 1 | 4.05 | 1 (ideal) |
   | Average per instruction | $740\,\mathrm{ps}$ | $1\,094\,\mathrm{ps}$ | $250\,\mathrm{ps}$ |
   | Latency of one `lw` | $740\,\mathrm{ps}$ | $1\,350\,\mathrm{ps}$ | $1\,250\,\mathrm{ps}$ |
   | Memories, adders | two memories, adders besides the ALU | one memory, only the ALU | two memories (or two caches), adders besides the ALU, plus four sets of pipeline registers |

   The pipeline obtains the highest throughput at the price of the most hardware, while the latency of a single instruction is not shortened. The next chapter shows that hazards make the actual CPI of a pipeline greater than 1.
