---
title: Multicycle Processors and Control Units
description: The limits of the single-cycle processor; the idea of the multicycle processor, its internal registers and shared-component datapath; step-by-step execution of each RV32I instruction class; the structure of the control unit and the finite-state machine of the main controller; hardwired control (logic and ROM implementations) and microprogrammed control (microinstructions, control store, microaddress formation, horizontal and vertical microinstructions); CPI and performance of the multicycle processor.
source_hash: 94bc7e5109f4
---

The **single-cycle processor** of [4.10.6](/4.10.6) completes every stage of an instruction in one clock cycle. Its structure is simple, but the clock cycle is set by the slowest instruction, and each component can be used only once per cycle. This chapter presents the first improvement: split the execution of an instruction into several shorter steps, each taking one clock cycle, let different instructions use different numbers of cycles, and reuse the same component in different steps. Such a processor is called a multicycle processor. Because the control signals now change from step to step, the control unit is no longer a purely combinational circuit but a **finite-state machine**. There are two classical ways to implement it, the hardwired control unit and the microprogrammed control unit; the latter was the standard way to build complex-instruction-set computers for more than half a century and is still used in x86 processors today. A multicycle processor has already divided instructions into steps; overlapping the steps of adjacent instructions gives the **pipeline** processor of the next chapter ([4.10.8](/4.10.8)). This chapter uses the instruction subset, component delays, and instruction mix of [4.10.6](/4.10.6), so that the three implementations can be compared.

## 7.1. Limits of the Single-Cycle Processor

**Example 7.1.1** Suppose the main components of a single-cycle processor have the following delays: memory $2\,\mathrm{ns}$, ALU and adders $2\,\mathrm{ns}$, register file $1\,\mathrm{ns}$ (the overhead of multiplexers and registers is ignored). The delays of the instruction classes are:

| Instruction | Components traversed | Delay |
|---|---|---|
| `lw` | instruction memory, register read, ALU, data memory, register write | $2 + 1 + 2 + 2 + 1 = 8\,\mathrm{ns}$ |
| `sw` | instruction memory, register read, ALU, data memory | $2 + 1 + 2 + 2 = 7\,\mathrm{ns}$ |
| arithmetic and logic | instruction memory, register read, ALU, register write | $2 + 1 + 2 + 1 = 6\,\mathrm{ns}$ |
| branches and jumps | instruction memory, register read, ALU | $2 + 1 + 2 = 5\,\mathrm{ns}$ |

In the program, `lw` is $25\%$ of the instructions, `sw` $10\%$, arithmetic and logic $45\%$, and branches and jumps $20\%$. The clock cycle of the single-cycle processor is $8\,\mathrm{ns}$, so 100 instructions take $800\,\mathrm{ns}$. If each instruction took only the time it needs (still executing one after another), the total would be

$$
25 \times 8 + 10 \times 7 + 45 \times 6 + 20 \times 5 = 640\,\mathrm{ns},
$$
which is $800/640 = 1.25$ times faster. This is the same conclusion as Example 6.5.2.

:::

The single-cycle processor has three problems:

- The clock cycle is set by the slowest instruction (`lw`); other instructions sit idle in the later part of the cycle. If multiplication, division, or floating-point operations are added, the cycle becomes much longer.
- Each component can be used only once per cycle, so components must be duplicated: one memory for instruction fetch and one for data access, one adder for PC $+ 4$ and one for the branch target, although the ALU is idle during instruction fetch. In the **von Neumann architecture**, by contrast, instructions and data are stored in the same memory.
- Most components spend most of the time merely holding their signals, so utilization is low.

The idea for improvement is to use a shorter clock cycle and let an instruction take several cycles, with simple instructions using fewer; the components then serve different steps of the same instruction in different cycles.

## 7.2. The Basic Idea of the Multicycle Processor

The design principles of the multicycle processor are:

- decompose the execution of an instruction into steps, each taking one clock cycle, and give each instruction only as many steps as it needs;
- balance the delays of the steps as far as possible, because the clock cycle is set by the longest step;
- let each step use only one main component (memory, register file, or ALU), so that these components can be shared among steps;
- let the control unit issue only the control signals needed by the current step.

This requires two things. First, the values needed by the next step must be saved, so internal registers are added at the outputs of the main components. Second, the processor must remember which step it is in, so a state register marks the step and the control unit becomes a finite-state machine.

**Definition 7.2.1 (Multicycle Processor)** A processor that decomposes the execution of each instruction into steps, takes one clock cycle per step, lets different instructions take different numbers of cycles, and reuses the same component in different steps is called a **multicycle processor**.

**Definition 7.2.2 (Instruction Register)** The register in the control unit that holds the instruction being executed and keeps it unchanged throughout the instruction cycle is called the **instruction register**, denoted IR.

In the single-cycle processor, the output of the instruction memory stays constant during the whole cycle, so no IR is needed; the memory of a multicycle processor is read and written for data in later steps, so the instruction must be saved in the fetch cycle. The multicycle processor of this chapter has the following internal registers:

| Register | Written | Contents |
|---|---|---|
| IR | fetch cycle (write enable IRWrite) | the current instruction, unchanged throughout the instruction cycle |
| OldPC | fetch cycle (write enable OldPCWrite) | the address of the current instruction; PC has already been incremented by 4 during fetch |
| A, B | every cycle | the values of rs1 and rs2 read from the register file |
| ALUOut | every cycle | the ALU result |
| MDR | every cycle | the data read from memory (memory data register) |

Chinese textbooks often write C for ALUOut and DR for MDR. If a value is used only in the next cycle, its register can be written in every cycle (A, B, ALUOut, and MDR need no write enable); if it must be held for several cycles, a write enable is needed (IR, OldPC, and PC, which is updated only in particular steps).

The path of every step is "register $\to$ one main component (with the multiplexers before and after it) $\to$ register", and the clock cycle only has to accommodate the longest such path.

## 7.3. The Multicycle Datapath

Compared with the single-cycle datapath of [4.10.6](/4.10.6), the multicycle datapath makes the following changes:

- Only one memory holds both instructions and data. Its address comes from PC (instruction fetch) or ALUOut (data access), selected by the multiplexer IorD; the data read goes to IR (in the fetch cycle) and to MDR, and the data written comes from B.
- Only one ALU is used; the separate adders for PC $+ 4$ and the branch target are gone. The A input of the ALU is selected by ALUSrcA among PC, OldPC, and A; the B input is selected by ALUSrcB among B, the constant 4, and the immediate.
- The branch comparison is also done by the ALU (subtraction gives Zero, and `slt`/`sltu` give less-than), so there is no separate comparator; the control unit derives the signal taken, which says whether the condition holds, from the comparison result and funct3.
- The input of PC is selected by PCSrc between the direct ALU output (PC $+ 4$ during fetch) and ALUOut (the branch target computed in an earlier step); the lowest bit of the PC input is tied to $0$, as `jalr` requires.
- The data written to the register file is selected by WBSel among ALUOut, MDR, and PC.

![The RV32I multicycle datapath: one memory (its address selected by IorD between PC and ALUOut), one ALU (inputs selected by ALUSrcA and ALUSrcB), and the internal registers OldPC, IR, MDR, A, B, and ALUOut; dashed lines are control signals from the control unit](./plots/multicycle-datapath.py)

The control signals are as follows (write enables not listed are $0$ in the other cycles):

| Signal | Values | Effect |
|---|---|---|
| PCWrite | $1$ | write PC unconditionally |
| Branch | $1$ | branch: write PC when taken $= 1$ |
| OldPCWrite | $1$ | save PC into OldPC |
| IorD | $0$: PC; $1$: ALUOut | memory address |
| MemWrite | $1$ | write memory (read when $0$) |
| IRWrite | $1$ | write IR |
| RegWrite | $1$ | write the register file |
| ALUSrcA | $0$: PC; $1$: OldPC; $2$: A | A input of the ALU |
| ALUSrcB | $0$: B; $1$: $4$; $2$: immediate | B input of the ALU |
| ALUOp | $0$: add; $1$: compare; $2$: determined by funct3 and inst[30]; $3$: output B | class of ALU operation |
| PCSrc | $0$: ALU result; $1$: ALUOut | source of PC |
| WBSel | $0$: ALUOut; $1$: MDR; $2$: PC | data written back to the register |

The write enable of PC is $\mathrm{PCEn} = \mathrm{PCWrite} \lor (\mathrm{Branch} \land \mathrm{taken})$. The main controller produces only the 2-bit ALUOp; a small combinational circuit (the ALU decoder) then combines it with funct3 and inst[30] to produce the actual ALU operation code, by the same rules as in the single-cycle controller ([4.10.6](/4.10.6#sec-6.4.2)). The immediate format depends only on the opcode, so ImmSel is decoded directly from the opcode in IR and does not change with the step.

## 7.4. Step-by-Step Execution of Each Instruction Class

In RISC-V an instruction can be fetched in one cycle. After the fetch, a branch needs two more steps (read registers and compare), an arithmetic or logic instruction needs three (read registers, operate, write back), and `lw` needs four (read registers, compute address, read memory, write back). The first two steps are the same for all instructions:

| Step | Operation | Remark |
|---|---|---|
| 1. Fetch | $\mathrm{IR} \gets \mathrm{MEM}[\mathrm{PC}]$; $\mathrm{OldPC} \gets \mathrm{PC}$; $\mathrm{PC} \gets \mathrm{PC} + 4$ | memory and ALU work in parallel |
| 2. Decode | $A \gets R[\mathrm{rs1}]$; $B \gets R[\mathrm{rs2}]$; $\mathrm{ALUOut} \gets \mathrm{OldPC} + \mathrm{Imm}$ | the ALU precomputes the branch target |

In step 2 the ALU would otherwise be idle, so whatever the instruction is, it first computes $\mathrm{OldPC} + \mathrm{Imm}$: for branches and `jal` this is the target, for `auipc` it is the result, and for other instructions it is discarded. OldPC must be used here rather than PC, because PC has already become PC $+ 4$ in step 1. After this the steps differ by instruction class:

| Instruction class | Step 3 | Step 4 | Step 5 | Cycles |
|---|---|---|---|---|
| R-type | $\mathrm{ALUOut} \gets A \mathbin{\mathrm{op}} B$ | $R[\mathrm{rd}] \gets \mathrm{ALUOut}$ | | 4 |
| I-type arithmetic | $\mathrm{ALUOut} \gets A \mathbin{\mathrm{op}} \mathrm{Imm}$ | $R[\mathrm{rd}] \gets \mathrm{ALUOut}$ | | 4 |
| `lui` | $\mathrm{ALUOut} \gets \mathrm{Imm}$ | $R[\mathrm{rd}] \gets \mathrm{ALUOut}$ | | 4 |
| `auipc` | $R[\mathrm{rd}] \gets \mathrm{ALUOut}$ | | | 3 |
| `lw` | $\mathrm{ALUOut} \gets A + \mathrm{Imm}$ | $\mathrm{MDR} \gets \mathrm{MEM}[\mathrm{ALUOut}]$ | $R[\mathrm{rd}] \gets \mathrm{MDR}$ | 5 |
| `sw` | $\mathrm{ALUOut} \gets A + \mathrm{Imm}$ | $\mathrm{MEM}[\mathrm{ALUOut}] \gets B$ | | 4 |
| branch | compare $A$ with $B$; if the condition holds, $\mathrm{PC} \gets \mathrm{ALUOut}$ | | | 3 |
| `jal` | $\mathrm{PC} \gets \mathrm{ALUOut}$; $R[\mathrm{rd}] \gets \mathrm{PC}$ | | | 3 |
| `jalr` | $\mathrm{ALUOut} \gets A + \mathrm{Imm}$ | $\mathrm{PC} \gets \mathrm{ALUOut}$; $R[\mathrm{rd}] \gets \mathrm{PC}$ | | 4 |

A few remarks:

- The last step of `jal` and `jalr` writes PC and rd at the same clock edge. The value written to rd is the value PC had before the edge, namely OldPC $+ 4$, which is exactly the return address; this relies on the **edge-triggered** clocking methodology.
- The target of `jalr` uses the value of rs1, which enters A only at the end of step 2, so `jalr` takes one more step than `jal`; it is also safe when rd and rs1 are the same register, because A already holds the old value.
- Each step uses the memory, the register file, and the ALU at most once each, so one memory and one ALU suffice.

**Example 7.4.1** Before the instruction `lw x5, 8(x6)` at address `0x100` executes, $R[\mathrm{x6}] = \mathtt{0x2000}$ and $\mathrm{MEM}[\mathtt{0x2008}] = 42$. The register changes cycle by cycle (each row gives the values written at the clock edge at the end of that cycle):

| Cycle | Step | Values written |
|---|---|---|
| 1 | fetch | IR $=$ `lw x5, 8(x6)`, OldPC $=$ `0x100`, PC $=$ `0x104` |
| 2 | decode | A $=$ `0x2000`; B $=$ $R[\mathrm{x8}]$ (in an I-type instruction the rs2 field is the low 5 bits $01000_2$ of the immediate, so the value read is useless); ALUOut $=$ `0x108` (useless) |
| 3 | address computation | ALUOut $=$ `0x2008` |
| 4 | memory read | MDR $= 42$ |
| 5 | write back | $R[\mathrm{x5}] = 42$ |

The B and ALUOut of step 2 are useless, but reading them does no harm: the datapath does the same thing for every instruction, and only the write enables decide which results are kept, for the same reason that the single-cycle processor reads a useless rs2 ([4.10.6](/4.10.6#sec-6.3.1)).

## 7.5. Structure of the Control Unit and the Main Controller

### 7.5.1. Structure of the Control Unit

The control unit directs the execution of instructions: it executes instructions one after another in the order set by the program and completes each instruction's function correctly in steps (fetch, analyze, execute). Concretely, in each step it supplies the control signals the functional units need to work in coordination. The control unit consists of:

1. the **program counter** PC, which holds the instruction address and can increment or accept a new value;
2. the instruction register IR, which holds the instruction, that is, the opcode and the operand addresses;
3. the step-marking circuit (timing generator, state register), which indicates which step each instruction is in and the order of the steps;
4. the control-signal generating circuit, which produces the signals each component needs from the instruction and the current step;
5. the clock source and the start/stop control circuit.

The steps in designing a multicycle control unit are: determine the datapath; divide instruction execution into steps (draw the instruction flowchart); assign the function of each step of each instruction and list the control signals (the instruction flow table, i.e., the two tables of the previous section); design a state machine for the execution steps; design the generating logic of each control signal.

### 7.5.2. The Finite-State Machine of the Main Controller

Turn the step tables of §7.4 into states: the first two steps are states shared by all instructions, after which the machine branches by opcode, and the last step of every instruction returns to the fetch state. The control signals of each state depend only on the state itself, so the main controller is a **Moore machine**.

```mermaid
stateDiagram-v2
  direction TB
  S0: S0 Fetch
  S1: S1 Decode
  S2: S2 Address
  S3: S3 Memory read
  S4: S4 Write back MDR
  S5: S5 Memory write
  S6: S6 R-type ALU
  S7: S7 Write back ALUOut
  S8: S8 I-type ALU
  S9: S9 Branch
  S10: S10 Jump
  S11: S11 lui
  [*] --> S0: reset
  S0 --> S1
  S1 --> S2: lw, sw, jalr
  S1 --> S6: R-type
  S1 --> S8: I-type arithmetic
  S1 --> S11: lui
  S1 --> S7: auipc
  S1 --> S9: branch
  S1 --> S10: jal
  S2 --> S3: lw
  S2 --> S5: sw
  S2 --> S10: jalr
  S3 --> S4
  S6 --> S7
  S8 --> S7
  S11 --> S7
  S4 --> S0
  S5 --> S0
  S7 --> S0
  S9 --> S0
  S10 --> S0
```

The operations and control signals of the states are as follows. Only signals with meaningful values are listed: write enables (PCWrite, Branch, OldPCWrite, MemWrite, IRWrite, RegWrite) not listed are $0$, and multiplexer selects not listed are **don't care** terms.

| State | Operation | Control signals |
|---|---|---|
| S0 fetch | $\mathrm{IR} \gets \mathrm{MEM}[\mathrm{PC}]$, $\mathrm{OldPC} \gets \mathrm{PC}$, $\mathrm{PC} \gets \mathrm{PC} + 4$ | IorD $= 0$, IRWrite, OldPCWrite, ALUSrcA $= 0$, ALUSrcB $= 1$, ALUOp $= 0$, PCSrc $= 0$, PCWrite |
| S1 decode | $A, B \gets R[\mathrm{rs1}], R[\mathrm{rs2}]$, $\mathrm{ALUOut} \gets \mathrm{OldPC} + \mathrm{Imm}$ | ALUSrcA $= 1$, ALUSrcB $= 2$, ALUOp $= 0$ |
| S2 address | $\mathrm{ALUOut} \gets A + \mathrm{Imm}$ | ALUSrcA $= 2$, ALUSrcB $= 2$, ALUOp $= 0$ |
| S3 memory read | $\mathrm{MDR} \gets \mathrm{MEM}[\mathrm{ALUOut}]$ | IorD $= 1$ |
| S4 write back MDR | $R[\mathrm{rd}] \gets \mathrm{MDR}$ | WBSel $= 1$, RegWrite |
| S5 memory write | $\mathrm{MEM}[\mathrm{ALUOut}] \gets B$ | IorD $= 1$, MemWrite |
| S6 R-type ALU | $\mathrm{ALUOut} \gets A \mathbin{\mathrm{op}} B$ | ALUSrcA $= 2$, ALUSrcB $= 0$, ALUOp $= 2$ |
| S7 write back ALUOut | $R[\mathrm{rd}] \gets \mathrm{ALUOut}$ | WBSel $= 0$, RegWrite |
| S8 I-type ALU | $\mathrm{ALUOut} \gets A \mathbin{\mathrm{op}} \mathrm{Imm}$ | ALUSrcA $= 2$, ALUSrcB $= 2$, ALUOp $= 2$ |
| S9 branch | if taken, $\mathrm{PC} \gets \mathrm{ALUOut}$ | ALUSrcA $= 2$, ALUSrcB $= 0$, ALUOp $= 1$, PCSrc $= 1$, Branch |
| S10 jump | $\mathrm{PC} \gets \mathrm{ALUOut}$, $R[\mathrm{rd}] \gets \mathrm{PC}$ | PCSrc $= 1$, PCWrite, WBSel $= 2$, RegWrite |
| S11 lui | $\mathrm{ALUOut} \gets \mathrm{Imm}$ | ALUSrcB $= 2$, ALUOp $= 3$ |

The address computation of `jalr` is the same as for `lw` and `sw`, and its last step is the same as for `jal`, so it needs no states of its own. As in the single-cycle controller, write enables must never be don't-cares. When an unrecognized opcode is encountered, S1 should go to exception handling ([4.10.10](/4.10.10)); here we simply let it return to S0.

## 7.6. The Hardwired Control Unit

**Definition 7.6.1 (Hardwired Control Unit)** A control unit that uses combinational logic circuits to produce the control signals directly from the content of the instruction (the opcode and other fields in IR), the current execution step (state or timing pulse), and the condition signals is called a **hardwired control unit**, also called a combinational-logic control unit.

A hardwired control unit consists of four parts: PC, IR, the timing generator (state register), and the control-signal generator. Every control signal can be written as

$$
\text{signal}_i = f_i(\text{instruction}, \text{step}, \text{condition}),
$$
usually a two-level AND–OR expression. For the state machine of the previous section, this is the standard implementation of a finite-state machine: a state register, next-state logic (whose inputs are the current state and the opcode), and output logic (whose only input is the current state).

**Example 7.6.1** Encode the 12 states with a **one-hot encoding** (state $S_k$ corresponds to flip-flop $s_k$); the output logic is then just an OR of states. From the table of the previous section:

$$
\begin{aligned}
\mathrm{RegWrite} &= s_4 + s_7 + s_{10}, &\quad \mathrm{IorD} &= s_3 + s_5, \\
\mathrm{PCWrite} &= s_0 + s_{10}, & \mathrm{PCSrc} &= s_9 + s_{10}, \\
\mathrm{ALUSrcA}[1] &= s_2 + s_6 + s_8 + s_9, & \mathrm{ALUSrcA}[0] &= s_1 .
\end{aligned}
$$
The next-state logic is likewise in AND–OR form; for example, the next state of $s_3$ is $s_3^{+} = s_2 \cdot \mathrm{isLoad}$, $s_{10}^{+} = s_1 \cdot \mathrm{isJal} + s_2 \cdot \mathrm{isJalr}$, and $s_0^{+} = s_4 + s_5 + s_7 + s_9 + s_{10}$, where $\mathrm{isLoad}$ and so on are decodes of the opcode.

:::

Described in SystemVerilog, the next-state logic and the output logic are each written as an `always_comb` block, and the synthesis tool chooses the state encoding and simplifies the logic:

```systemverilog
module mc_control (
  input  logic       clk, rst,
  input  logic [6:0] opcode,
  output logic       pc_write, branch, oldpc_write, ior_d, mem_write, ir_write, reg_write,
  output logic [1:0] alu_src_a, alu_src_b, alu_op, wb_sel,
  output logic       pc_src
);
  typedef enum logic [3:0] {FETCH, DECODE, MEMADR, MEMREAD, MEMWB, MEMWRITE,
                            EXECR, ALUWB, EXECI, BRANCH, JUMP, LUI} state_t;
  state_t state, next;

  localparam logic [6:0] OP_R = 7'b0110011, OP_I = 7'b0010011, OP_LOAD = 7'b0000011,
                         OP_STORE = 7'b0100011, OP_BRANCH = 7'b1100011, OP_JAL = 7'b1101111,
                         OP_JALR = 7'b1100111, OP_LUI = 7'b0110111, OP_AUIPC = 7'b0010111;

  always_ff @(posedge clk)
    if (rst) state <= FETCH;
    else     state <= next;

  // next-state logic
  always_comb begin
    next = FETCH;
    case (state)
      FETCH:  next = DECODE;
      DECODE:
        case (opcode)
          OP_LOAD, OP_STORE, OP_JALR: next = MEMADR;
          OP_R:                       next = EXECR;
          OP_I:                       next = EXECI;
          OP_LUI:                     next = LUI;
          OP_AUIPC:                   next = ALUWB;
          OP_BRANCH:                  next = BRANCH;
          OP_JAL:                     next = JUMP;
          default:                    next = FETCH;   // illegal instruction: trap in a full design
        endcase
      MEMADR:
        case (opcode)
          OP_LOAD:  next = MEMREAD;
          OP_STORE: next = MEMWRITE;
          default:  next = JUMP;                      // jalr
        endcase
      MEMREAD:                 next = MEMWB;
      EXECR, EXECI, LUI:       next = ALUWB;
      default:                 next = FETCH;          // MEMWB, MEMWRITE, ALUWB, BRANCH, JUMP
    endcase
  end

  // output logic (Moore): depends on the state only
  always_comb begin
    {pc_write, branch, oldpc_write, ior_d, mem_write, ir_write, reg_write, pc_src} = '0;
    alu_src_a = 2'd0; alu_src_b = 2'd0; alu_op = 2'd0; wb_sel = 2'd0;
    case (state)
      FETCH:    begin ir_write = 1; oldpc_write = 1; alu_src_b = 2'd1; pc_write = 1; end
      DECODE:   begin alu_src_a = 2'd1; alu_src_b = 2'd2; end
      MEMADR:   begin alu_src_a = 2'd2; alu_src_b = 2'd2; end
      MEMREAD:  ior_d = 1;
      MEMWB:    begin wb_sel = 2'd1; reg_write = 1; end
      MEMWRITE: begin ior_d = 1; mem_write = 1; end
      EXECR:    begin alu_src_a = 2'd2; alu_op = 2'd2; end
      ALUWB:    reg_write = 1;
      EXECI:    begin alu_src_a = 2'd2; alu_src_b = 2'd2; alu_op = 2'd2; end
      BRANCH:   begin alu_src_a = 2'd2; alu_op = 2'd1; pc_src = 1; branch = 1; end
      JUMP:     begin pc_src = 1; pc_write = 1; wb_sel = 2'd2; reg_write = 1; end
      LUI:      begin alu_src_b = 2'd2; alu_op = 2'd3; end
      default:  ;
    endcase
  end
endmodule
```

The control logic can also be implemented with a **ROM**: the current state and the opcode serve as the address, and the control signals and the next state are the stored word. The lowest two bits of the opcode of a 32-bit RISC-V instruction are always $11$, so only the 5 bits inst[6:2] are needed; the state takes 4 bits, so the address has 9 bits in total. Of the control signals, 8 are 1 bit wide (PCWrite, Branch, OldPCWrite, IorD, MemWrite, IRWrite, RegWrite, PCSrc) and 4 are 2 bits wide, 16 bits in all; adding the 4-bit next state, the ROM holds $2^9 \times 20 = 10\,240$ bits. Since the output of a Moore machine depends only on the current state, the same set of control signals is repeated $2^5$ times in the ROM. Splitting it into two ROMs gives an output ROM of $2^4 \times 16 = 256$ bits and a next-state ROM of $2^9 \times 4 = 2\,048$ bits, $2\,304$ bits in total, less than a quarter of the original. The next-state ROM still contains a great deal of repetition (only the next states of S1 and S2 depend on the opcode); a **PLA**, which implements only the product terms actually needed, is smaller still.

The hardwired control unit is fast and suits RISC processors with regular instruction formats and few execution steps. Its drawbacks are that the logic is irregular, that design and verification become hard when the instruction set is complex, and that modifying or extending instructions requires redesigning the circuit.

## 7.7. The Microprogrammed Control Unit

### 7.7.1. Basic Concepts

In 1951 Wilkes proposed another way to build a control unit: since the control signals of each step are a fixed set of 0s and 1s, store them in a memory, so that executing an instruction means reading out, in turn, the control words of that instruction's steps. Designing the control unit then becomes writing a "program", which is microprogrammed control.

**Definition 7.7.1 (Micro-operation)** A single control signal sent from the control unit to the datapath is called a **microcommand**; the most basic operation that the datapath performs under a microcommand (such as enabling one input of a multiplexer or writing a register) is called a **micro-operation**.

**Definition 7.7.2 (Microinstruction and Microprogram)** A control word that encodes the set of microcommands issued together in one clock cycle, together with the information that determines the address of the next microinstruction, is called a **microinstruction**; the sequence of microinstructions that carries out one machine instruction (or a common step such as instruction fetch) is called a **microprogram**.

**Definition 7.7.3 (Microprogrammed Control Unit)** A control unit that stores all microprograms in a **control store**, reads out microinstructions one by one according to the microaddress, and produces the control signals from them is called a **microprogrammed control unit**.

A microprogrammed control unit consists of:

1. the control store, usually a ROM, which holds all microprograms and is accessed by microaddress;
2. the microinstruction register, which holds the microinstruction just read; its control fields go to the components and its sequencing field goes to the next-address logic;
3. the next-address logic (microaddress formation circuit), which determines the address of the next microinstruction from the sequencing field of the microinstruction, the opcode of the instruction, and the condition signals; here "mapping" gives, from the opcode, the address of the first microinstruction of that instruction's microprogram;
4. the PC, IR, and clock, the same as in the hardwired control unit.

A microprogram and a state machine are two ways of writing the same thing: a microinstruction corresponds to a state, its control fields are the outputs of that state, and its sequencing field is the next-state function. The difference lies in how the next state is represented: a state machine uses arbitrary logic functions, whereas a microprogram lets most states "fall through" to the next one or jump to a fixed address, and branches by opcode in only a few states.

### 7.7.2. Microinstruction Format and the Microprogram

Write the state machine of §7.5 as a microprogram. Each microinstruction is divided into fields, each controlling one part of the datapath:

| Field | Bits | Values and meaning |
|---|---|---|
| ALU | 2 | Add (ALUOp $= 0$), Cmp ($1$), Func ($2$), PassB ($3$) |
| SRC1 | 2 | PC, OldPC, A (ALUSrcA) |
| SRC2 | 2 | B, 4, Imm (ALUSrcB) |
| Register | 2 | none, write ALUOut, write MDR, write PC (RegWrite and WBSel) |
| Memory | 2 | none, read PC (also write IR and OldPC), read ALUOut, write ALUOut (IorD, MemWrite, IRWrite, OldPCWrite) |
| PC write | 2 | none, write ALU result, conditionally write ALUOut, write ALUOut (PCWrite, Branch, PCSrc) |
| Sequencing | 2 | Next (use the next-address field), Dispatch 1, Dispatch 2 |
| Next address | 4 | address of the next microinstruction when sequencing is Next |

The microprogram follows (a blank means the field is empty or don't-care):

| Address | Label | ALU | SRC1 | SRC2 | Register | Memory | PC write | Sequencing |
|---|---|---|---|---|---|---|---|---|
| 0 | Fetch | Add | PC | 4 | | read PC | ALU | Next 1 |
| 1 | Decode | Add | OldPC | Imm | | | | Dispatch 1 |
| 2 | MemAdr | Add | A | Imm | | | | Dispatch 2 |
| 3 | MemRead | | | | | read ALUOut | | Next 4 |
| 4 | MemWB | | | | write MDR | | | Next 0 |
| 5 | MemWrite | | | | | write ALUOut | | Next 0 |
| 6 | ExecR | Func | A | B | | | | Next 7 |
| 7 | ALUWB | | | | write ALUOut | | | Next 0 |
| 8 | ExecI | Func | A | Imm | | | | Next 7 |
| 9 | Branch | Cmp | A | B | | | conditionally write ALUOut | Next 0 |
| 10 | Jump | | | | write PC | | write ALUOut | Next 0 |
| 11 | Lui | PassB | | Imm | | | | Next 7 |

The two dispatch tables (the "mapping") are addressed by inst[6:2] of the opcode:

| Instruction | Dispatch 1 | Dispatch 2 |
|---|---|---|
| `lw` | 2 (MemAdr) | 3 (MemRead) |
| `sw` | 2 (MemAdr) | 5 (MemWrite) |
| `jalr` | 2 (MemAdr) | 10 (Jump) |
| R-type | 6 (ExecR) | |
| I-type arithmetic | 8 (ExecI) | |
| `lui` | 11 (Lui) | |
| `auipc` | 7 (ALUWB) | |
| branch | 9 (Branch) | |
| `jal` | 10 (Jump) | |

The address of a microinstruction is exactly the state number. Such a microinstruction is 18 bits wide, so the control store holds $12 \times 18 = 216$ bits, plus two dispatch tables of $2^5 \times 4$ bits each. To add an instruction, one writes a few new microinstructions and changes the dispatch tables, without redesigning any logic.

### 7.7.3. Forming the Microaddress

There are several ways to form the address of the next microinstruction:

- Counter method (incremental method): a microprogram counter $\mu$PC is incremented by 1 for sequential execution, and a microinstruction supplies the branch address when a jump is needed. Microinstructions are short, but branching is inflexible.
- Explicit-address method (next-address field method): every microinstruction carries a next-address field that gives the successor's address directly, like Next above. Branching is flexible, but microinstructions are longer.
- Multiway branch: one of several candidate addresses is selected according to the opcode (a dispatch table or mapping ROM) or a condition signal (such as taken or Zero), which amounts to a conditional branch in the microprogram.

Real microprogrammed control units combine them: most microinstructions fall through or jump back to fetch, and only a few places, such as decode, branch by opcode.

### 7.7.4. Horizontal and Vertical Microinstructions

By how the fields are encoded, microinstructions fall into two classes:

| | Horizontal microinstruction | Vertical microinstruction |
|---|---|---|
| Encoding | one bit per microcommand (direct control), or a few mutually exclusive fields | encoded with a micro-opcode like a machine instruction; one microinstruction performs only one or two micro-operations |
| Width | wide (tens to over a hundred bits) | narrow (a dozen or so bits) |
| Parallelism | one microinstruction issues many microcommands at once | low; more microinstructions are needed per machine instruction |
| Speed | fast: usable as soon as read | slow: fields must be decoded first |
| Microprogram | short, but writing it requires knowing the details of the datapath | long, but easier to write |

The format above is a field-encoded horizontal microinstruction: mutually exclusive microcommands (for example the three values of ALUSrcA) are encoded in one field, which compresses the width from 22 bits for direct control (16 control bits $+$ 2 sequencing bits $+$ 4 next-address bits) to 18 bits, at the price of a small decoder for each field.

### 7.7.5. Comparing the Two Control Units and the Place of Microprogramming

| | Hardwired control unit | Microprogrammed control unit |
|---|---|---|
| Implementation | combinational logic (gates, PLA) | control store (ROM) $+$ next-address logic |
| Speed | fast | slower: the control store is read at every step |
| Regularity | irregular, hard to design and verify | regular; design resembles programming |
| Modification and extension | the circuit must be redesigned | rewrite the microprogram |
| Suitable for | simple instructions, few steps (RISC) | complex instructions, many steps (CISC) |

Microprogrammed control became the mainstream in the 1960s and 1970s. Most models of the IBM System/360 (1964) used microprograms to implement one instruction set on hardware of widely different speed and price; this is exactly the separation of **instruction set architecture** from implementation ([4.10.1](/4.10.1)). Complex instruction sets such as DEC's VAX also relied on a great deal of microcode. In the 1980s, memory became cheap and instruction caches fast enough that the designers of **reduced instruction set computers** argued that rather than have hardware interpret complex instructions, the compiler should generate simple instructions directly; RISC processors therefore generally adopted hardwired control ([4.10.2](/4.10.2)). Today's x86 processors use both: common instructions are translated directly by hardware decoders into RISC-like micro-operations ($\mu$ops) that enter the pipeline, and only a few complex instructions (such as string operations and `cpuid`) have their micro-operations read out in sequence from the microcode ROM. Microcode can also be patched at boot time by the BIOS or the operating system to fix processor design errors; since 2018, some mitigations for security vulnerabilities such as Spectre have been released as microcode updates.

## 7.8. Performance of the Multicycle Processor

The CPU time of a multicycle processor is still the instruction count $\times$ **CPI** $\times$ **clock cycle time**, but now CPI is greater than 1 and is the weighted average of the cycle counts of the instruction classes (Eq. (1.2)), while the clock cycle is set by the longest step.

**Example 7.8.1** Reuse the component delays of Example 6.5.1: $t_{\mathrm{pcq}} = 30\,\mathrm{ps}$, memory $200\,\mathrm{ps}$, register-file read $100\,\mathrm{ps}$, immediate generation $50\,\mathrm{ps}$, multiplexer $20\,\mathrm{ps}$, ALU $150\,\mathrm{ps}$, $t_{\mathrm{su}} = 20\,\mathrm{ps}$. The longest path of each step is:

| Step | Path | Delay |
|---|---|---|
| memory access (fetch, data read or write) | PC or ALUOut → IorD → memory → IR or MDR | $30 + 20 + 200 + 20 = 270\,\mathrm{ps}$ |
| computing OldPC $+$ Imm in decode | IR → ImmGen → ALUSrcB → ALU → ALUOut | $30 + 50 + 20 + 150 + 20 = 270\,\mathrm{ps}$ |
| ALU operation | A, B → ALUSrcA/B → ALU → ALUOut | $30 + 20 + 150 + 20 = 220\,\mathrm{ps}$ |
| computing PC $+ 4$ in fetch | PC → ALUSrcA → ALU → PCSrc → PC | $30 + 20 + 150 + 20 + 20 = 240\,\mathrm{ps}$ |
| register read | IR → register file → A, B | $30 + 100 + 20 = 150\,\mathrm{ps}$ |
| register write | ALUOut, MDR, or PC → WBSel → register file | $30 + 20 + 20 = 70\,\mathrm{ps}$ |

The clock cycle is $T_{\mathrm{c}} = 270\,\mathrm{ps}$. With the instruction mix of Example 6.5.2 (`lw` $25\%$, `sw` $10\%$, arithmetic and logic $45\%$, branches $15\%$, jumps $5\%$, with jumps counted as `jal`, 3 cycles),

$$
\mathrm{CPI} = 0.25 \times 5 + 0.10 \times 4 + 0.45 \times 4 + 0.15 \times 3 + 0.05 \times 3 = 4.05 ,
$$
so an instruction takes $4.05 \times 270 \approx 1094\,\mathrm{ps}$ on average, about $48\%$ slower than the $740\,\mathrm{ps}$ of the single-cycle processor.

:::

This result shows that a multicycle processor is not necessarily faster than a single-cycle one. There are two reasons. First, the steps are unbalanced: the ALU operation needs only $220\,\mathrm{ps}$ and the register write only $70\,\mathrm{ps}$, yet each occupies a full $270\,\mathrm{ps}$ cycle. Second, every step pays the register overhead $t_{\mathrm{pcq}} + t_{\mathrm{su}} = 50\,\mathrm{ps}$, which an `lw` pays five times and the single-cycle design only once. The estimate of Example 7.1.1 ignored these overheads and assumed each instruction could take exactly the time it needs, so it was optimistic. The real benefits of the multicycle processor are:

- less hardware: one memory and one ALU, with no extra adders or comparators;
- long-latency operations no longer slow down all instructions: multiplication, division, and floating-point operations can take several cycles while the clock cycle stays the same;
- step-wise execution lays the foundation for microprogrammed control and pipelining.

**Example 7.8.2** Add a multiply instruction `mul` to the instruction set of Example 7.8.1. Let the combinational multiplier have a delay of $1\,200\,\mathrm{ps}$, and let $2\%$ of the instructions be `mul` (taken from the arithmetic and logic instructions, which drop to $43\%$). The critical path of the single-cycle processor becomes

$$
30 + 200 + 100 + 20 + 1\,200 + 20 + 20 = 1\,590\,\mathrm{ps},
$$
and all instructions execute with this cycle. The multicycle processor splits the multiplication into 6 steps of about $200\,\mathrm{ps}$ each (for example an iterative multiplier that accumulates several partial products per step, [4.10.5](/4.10.5)), so that each step plus the register overhead stays within $270\,\mathrm{ps}$; `mul` takes $2 + 6 + 1 = 9$ cycles in all, and the clock cycle is unchanged:

$$
\mathrm{CPI} = 0.25 \times 5 + 0.10 \times 4 + 0.43 \times 4 + 0.02 \times 9 + 0.15 \times 3 + 0.05 \times 3 = 4.15 ,
$$
so an instruction takes $4.15 \times 270 \approx 1\,121\,\mathrm{ps}$ on average, which is $1\,590 / 1\,121 \approx 1.42$ times faster than the single-cycle processor.

:::

Another weakness of the multicycle processor is that component utilization is still low: at any moment only one step is active, so the ALU is idle while the memory is busy and vice versa. Since instructions have already been divided into steps, the natural idea is to let different steps of different instructions proceed at the same time, which is the pipeline of the next chapter.

## Summary

| Topic | Key points |
|---|---|
| Limits of single-cycle | clock cycle set by the slowest instruction; components cannot be reused; low utilization |
| Idea of multicycle | one cycle per step, balanced step delays, one main component per step; internal registers IR, OldPC, A, B, ALUOut, and MDR hold intermediate results |
| Datapath | one memory (IorD selects the address), one ALU (ALUSrcA and ALUSrcB select the inputs; it doubles as PC adder and comparator); PCSrc, WBSel |
| Step-by-step execution | fetch and decode (precomputing OldPC $+$ Imm) are common steps; branch, `jal`, `auipc` take 3 cycles; R-type, I-type, `sw`, `jalr`, `lui` take 4; `lw` takes 5 |
| Main controller | Moore finite-state machine with 12 states; control signals depend only on the state, the next state on the state and opcode |
| Hardwired control unit | signal $= f$(instruction, step, condition); built from gates, ROM ($2^9 \times 20$ bits, $2\,304$ bits after splitting), or PLA; fast but irregular |
| Microprogrammed control unit | microcommand, micro-operation, microinstruction, microprogram, control store; next-address field and dispatch tables; horizontal and vertical; regular and easy to modify, used for CISC, and x86 still keeps microcode today |
| Performance | CPI is a weighted average (4.05 in the example), $T_{\mathrm{c}}$ is set by the longest step (270 ps); because of unbalanced steps and register overhead it is not necessarily faster than single-cycle, but wins when long-latency operations exist |

## Questions

1. Why does the multicycle processor need OldPC? What goes wrong if OldPC is removed and PC $+ 4$ is computed again in the decode cycle?

   **Answer** The fetch cycle has already changed PC to PC $+ 4$, while the targets of branches, `jal`, and `auipc` are computed relative to the address of the current instruction, so the old PC must be saved. The alternative is not to update PC during fetch and to compute PC $+ 4$ with the ALU in the decode cycle; but the ALU in the decode cycle is used to precompute the branch target, so the two conflict, and one must add a cycle or an adder. One could also compute $\mathrm{PC} - 4 + \mathrm{Imm}$ in the decode cycle, folding $-4$ into the immediate, but this needs an extra addition; saving OldPC takes only one register and is the simplest.

2. Using the component delays of Example 7.1.1 (memory and ALU $2\,\mathrm{ns}$, register file $1\,\mathrm{ns}$, register overhead ignored) and its instruction mix (`lw` $25\%$, `sw` $10\%$, arithmetic and logic $45\%$, branches and jumps $20\%$), compare the time for the single-cycle processor and the multicycle processor of this chapter to execute 100 instructions.

   **Answer** Single-cycle: $100 \times 8 = 800\,\mathrm{ns}$. The clock cycle of the multicycle processor is set by the longest step (memory or ALU) and is $2\,\mathrm{ns}$; counting branches and jumps as 3 cycles, $\mathrm{CPI} = 0.25 \times 5 + 0.10 \times 4 + 0.45 \times 4 + 0.20 \times 3 = 4.05$, and the execution time is $100 \times 4.05 \times 2 = 810\,\mathrm{ns}$, slightly slower than single-cycle. The reason is that the register-read and register-write steps need only $1\,\mathrm{ns}$ but each occupies a $2\,\mathrm{ns}$ cycle, so $2\,\mathrm{ns}$ of the 5 cycles of `lw` is wasted. This shows that the key to a multicycle design is balancing the steps; the advantage of real multicycle processors comes from shared hardware and support for long-latency operations (Example 7.8.2), not from simple instructions like these.

3. Can steps 4 and 5 of `lw` (memory read, write back MDR) be merged into one step so that `lw` takes only 4 cycles? Is this worthwhile with the delays of Example 7.8.1?

   **Answer** The merged path is ALUOut → IorD → memory → WBSel → register file, with delay $30 + 20 + 200 + 20 + 20 = 290\,\mathrm{ps}$, which exceeds $270\,\mathrm{ps}$. If `lw` stays at 5 cycles, $T_{\mathrm{c}} = 270\,\mathrm{ps}$ and $\mathrm{CPI} = 4.05$, giving $1\,094\,\mathrm{ps}$ per instruction; if merged, $T_{\mathrm{c}} = 290\,\mathrm{ps}$ and $\mathrm{CPI} = 4.05 - 0.25 = 3.80$, giving $1\,102\,\mathrm{ps}$ per instruction. The two are almost the same, the latter slightly slower, because the longer cycle affects all instructions while the saved cycle belongs to only $25\%$ of them.

4. What must be changed in the main controller to support `slli`, `srli`, and `srai`? What about the multiply instruction `mul` (R-type, a 5-cycle multiplication)?

   **Answer** The shift-immediate instructions are I-type arithmetic instructions (opcode `0010011`) and go through S1 → S8 → S7; the only requirement is that the ALU decoder use inst[30] to distinguish logical from arithmetic right shifts when funct3 is `101` ([4.10.6](/4.10.6#sec-6.4.2)), and the main controller is unchanged. `mul` has the same opcode as the R-type instructions and is distinguished by funct7 $= 0000001$, so the next-state logic must look at funct7: from S1 the machine enters a new multiplication state M1, passes through the five states M1–M5 (in each the multiplier completes one step, and the result finally goes to ALUOut or to the multiplier's result register), and then enters S7 for write back. In a microprogram, one only adds 5 microinstructions and maps `mul` to M1 in the dispatch table (the dispatch-table address must be extended to include this bit of funct7).

5. If horizontal microinstructions with direct control were used, how large a control store would the microprogram of §7.7.2 need? If the control store is limited to $12$ words, each only 8 bits wide, how should the microinstructions be designed?

   **Answer** With direct control each microinstruction has 16 control bits, 2 sequencing bits, and 4 next-address bits, 22 bits in all, so the control store is $12 \times 22 = 264$ bits. With a width limit of 8 bits, only vertical microinstructions are possible: for example, use a 3-bit micro-opcode for classes of micro-operations such as "ALU operation", "memory access", "write register", "write PC", and "dispatch", and use the remaining 5 bits as an operand field (selecting a source, a destination, or the next address). An original state often has to be split into several vertical microinstructions; fetch, for example, must separately do two things, read memory into IR and compute PC $+ 4$ into PC, so 12 words cannot hold the whole microprogram, and the number of cycles per instruction also increases. This shows that vertical microinstructions trade speed for control-store width.

6. Why do today's x86 processors still keep microcode, while RISC-V processors generally do not?

   **Answer** The x86 instruction set must stay compatible with software decades old, and it contains many complex, rarely used instructions (string operations, `cpuid`, some system instructions) that are expensive to implement in hardware one by one; writing them as microcode saves hardware and also allows design errors and security vulnerabilities to be fixed with microcode patches after shipping. Common instructions are translated directly by hardware into micro-operations without passing through the microcode ROM, so microcode does not slow down the common case. RISC-V instructions are simple and regular, each can be decoded directly into datapath control signals, and hardwired control is enough; its complex functions (such as misaligned access and some privileged operations) can be handled by software exception handlers.
