---
title: 多周期处理器与控制器
description: 单周期处理器的局限；多周期处理器的思想、内部寄存器与共享部件的数据通路；RV32I 各类指令的分步执行；控制器的组成与主控制器有限状态机；硬连线控制器（逻辑与 ROM 实现）与微程序控制器（微指令、控制存储器、微地址的形成、水平与垂直微指令）；多周期处理器的 CPI 与性能。
---

[4.10.6](/4.10.6) 的**单周期处理器**让每条指令在一个时钟周期内走完全部阶段，结构简单，但时钟周期由最慢的指令决定，每个部件在一个周期内只能用一次。本章介绍第一种改进：把指令的执行拆成几个较短的步骤，每步占一个时钟周期，不同指令用不同的周期数，同一个部件在不同的步骤中重复使用。这样的处理器称为多周期处理器。由于控制信号随步骤变化，控制器不再是单纯的组合电路，而是一个**有限状态机**；实现它有两种经典的方式，即硬连线控制器与微程序控制器，后者在半个多世纪里是复杂指令系统计算机的标准做法，至今仍在 x86 处理器中使用。多周期处理器已把指令分成了步骤，再让相邻指令的步骤重叠执行就得到下一章的**流水线**处理器（[4.10.8](/4.10.8)）；本章使用 [4.10.6](/4.10.6) 的指令子集、部件延迟和指令比例，以便比较三种实现方式。

## 7.1. 单周期处理器的局限

**例 7.1.1** 设某单周期处理器各主要部件的延迟为：存储器 $2\,\mathrm{ns}$，ALU 与加法器 $2\,\mathrm{ns}$，寄存器堆 $1\,\mathrm{ns}$（忽略多路选择器与寄存器的开销）。各类指令的延迟为：

| 指令 | 经过的部件 | 延迟 |
|---|---|---|
| `lw` | 指令存储器、读寄存器、ALU、数据存储器、写寄存器 | $2 + 1 + 2 + 2 + 1 = 8\,\mathrm{ns}$ |
| `sw` | 指令存储器、读寄存器、ALU、数据存储器 | $2 + 1 + 2 + 2 = 7\,\mathrm{ns}$ |
| 算术逻辑指令 | 指令存储器、读寄存器、ALU、写寄存器 | $2 + 1 + 2 + 1 = 6\,\mathrm{ns}$ |
| 分支与跳转 | 指令存储器、读寄存器、ALU | $2 + 1 + 2 = 5\,\mathrm{ns}$ |

程序中 `lw` 占 $25\%$、`sw` 占 $10\%$、算术逻辑指令占 $45\%$、分支与跳转占 $20\%$。单周期处理器的时钟周期是 $8\,\mathrm{ns}$，执行 100 条指令需要 $800\,\mathrm{ns}$。如果每条指令只用它需要的时间（仍然一条接一条地执行），则需要

$$
25 \times 8 + 10 \times 7 + 45 \times 6 + 20 \times 5 = 640\,\mathrm{ns},
$$
快 $800/640 = 1.25$ 倍。这与例 6.5.2 是同一个结论。

:::

单周期处理器有三个问题：

- 时钟周期由最慢的指令（`lw`）决定，其他指令在周期的后段闲置；若加入乘除法或浮点运算，周期还要长得多。
- 每个部件在一个周期内只能使用一次，必须重复设置：取指令和访问数据各需一个存储器，PC $+ 4$ 和分支目标各需一个加法器，尽管 ALU 在取指时是空闲的。而在**冯·诺依曼结构**中，指令和数据本来存放在同一个存储器里。
- 各部件的大部分时间在保持信号，利用率低。

改进的思路是用一个较短的时钟周期，让一条指令用若干个周期完成，简单的指令少用几个周期；各部件在不同的周期中为同一条指令的不同步骤服务。

## 7.2. 多周期处理器的基本思想

多周期处理器的设计原则是：

- 把指令的执行过程分解成若干步骤，每个步骤占用一个时钟周期，每条指令只占用它需要的步骤数；
- 尽量平衡各步骤的延迟，因为时钟周期由最长的步骤决定；
- 每个步骤尽量只使用一个主要部件（存储器、寄存器堆或 ALU），使这些部件可以在不同步骤间共享；
- 控制器只给出当前步骤所需要的控制信号。

这要求两件事：一是保存好下一步要用到的值，为此在主要部件的输出端增加内部寄存器；二是记住当前执行到哪一步，为此用一个状态寄存器标记步骤，控制器成为有限状态机。

**定义 7.2.1（多周期处理器）** 把每条指令的执行分解为若干步骤、每个步骤占用一个时钟周期、不同指令占用不同的周期数，并在不同步骤中重复使用同一个部件的处理器称为**多周期处理器**。

**定义 7.2.2（指令寄存器）** 控制器中保存当前正在执行的指令、使其在整个指令周期内保持不变的寄存器称为**指令寄存器**，记作 IR。

单周期处理器中，指令存储器的输出在整个周期内保持不变，所以不需要 IR；多周期处理器的存储器在后面的步骤里还要读写数据，必须在取指的那个周期把指令保存下来。本章的多周期处理器有以下内部寄存器：

| 寄存器 | 何时写入 | 内容 |
|---|---|---|
| IR | 取指周期（写使能 IRWrite） | 当前指令，整个指令周期内不变 |
| OldPC | 取指周期（写使能 OldPCWrite） | 当前指令的地址；PC 在取指时已加 4 |
| A、B | 每个周期 | 寄存器堆读出的 rs1、rs2 的值 |
| ALUOut | 每个周期 | ALU 的结果 |
| MDR | 每个周期 | 从存储器读出的数据（memory data register） |

中文教材常把 ALUOut 记作 C、把 MDR 记作 DR。一个值如果只在下一个周期使用，它所在的寄存器可以每个周期都写入（A、B、ALUOut、MDR 不需要写使能）；如果要保持好几个周期，就需要写使能（IR、OldPC，以及只在特定步骤更新的 PC）。

每个步骤的路径都是"寄存器 → 一个主要部件（及其前后的多路选择器）→ 寄存器"，时钟周期只需容纳其中最长的一段。

## 7.3. 多周期数据通路

与 [4.10.6](/4.10.6) 的单周期数据通路相比，多周期数据通路做了以下改动：

- 只用一个存储器存放指令和数据。它的地址来自 PC（取指令）或 ALUOut（读写数据），由多路选择器 IorD 选择；读出的数据送 IR（取指周期）和 MDR，写入的数据来自 B。
- 只用一个 ALU，不再单设计算 PC $+ 4$ 和分支目标的加法器。ALU 的 A 输入由 ALUSrcA 在 PC、OldPC 与 A 之间选择，B 输入由 ALUSrcB 在 B、常数 4 与立即数之间选择。
- 分支的比较也由 ALU 完成（减法得到 Zero，`slt`/`sltu` 得到小于），不再单设比较器；控制器由比较结果与 funct3 得到条件是否成立的信号 taken。
- PC 的输入由 PCSrc 在 ALU 的直接输出（取指时的 PC $+ 4$）与 ALUOut（前一步算好的转移目标）之间选择；PC 输入的最低位接 $0$，以满足 `jalr` 的要求。
- 写入寄存器堆的数据由 WBSel 在 ALUOut、MDR 与 PC 之间选择。

![RV32I 多周期数据通路：一个存储器（地址由 IorD 在 PC 与 ALUOut 之间选择）、一个 ALU（输入由 ALUSrcA、ALUSrcB 选择），以及内部寄存器 OldPC、IR、MDR、A、B、ALUOut；虚线是控制单元发出的控制信号](./plots/multicycle-datapath.py)

控制信号如下（未列出的写使能在其他周期为 $0$）：

| 信号 | 取值 | 作用 |
|---|---|---|
| PCWrite | $1$ | 无条件写 PC |
| Branch | $1$ | 分支：taken $= 1$ 时写 PC |
| OldPCWrite | $1$ | 把 PC 保存到 OldPC |
| IorD | $0$：PC；$1$：ALUOut | 存储器地址 |
| MemWrite | $1$ | 写存储器（为 $0$ 时读） |
| IRWrite | $1$ | 写 IR |
| RegWrite | $1$ | 写寄存器堆 |
| ALUSrcA | $0$：PC；$1$：OldPC；$2$：A | ALU 的 A 输入 |
| ALUSrcB | $0$：B；$1$：$4$；$2$：立即数 | ALU 的 B 输入 |
| ALUOp | $0$：加；$1$：比较；$2$：由 funct3、inst[30] 决定；$3$：输出 B | ALU 运算的类别 |
| PCSrc | $0$：ALU 结果；$1$：ALUOut | PC 的来源 |
| WBSel | $0$：ALUOut；$1$：MDR；$2$：PC | 写回寄存器的数据 |

PC 的写使能是 $\mathrm{PCEn} = \mathrm{PCWrite} \lor (\mathrm{Branch} \land \mathrm{taken})$。主控制器只给出 2 位的 ALUOp，再由一个小的组合电路（ALU 译码器）结合 funct3 与 inst[30] 产生 ALU 的具体运算编码，其规则与单周期的控制器相同（[4.10.6](/4.10.6#sec-6.4.2)）。立即数的格式只取决于操作码，因此 ImmSel 由 IR 中的 opcode 直接译码得到，不随步骤变化。

## 7.4. 各类指令的分步执行

RISC-V 的取指令可以在一个周期内完成；取指之后，分支指令还需要读寄存器和比较两步，算术逻辑指令需要读寄存器、运算、写回三步，`lw` 需要读寄存器、算地址、读存储器、写回四步。所有指令的前两步相同：

| 步骤 | 操作 | 说明 |
|---|---|---|
| 1. 取指 | $\mathrm{IR} \gets \mathrm{MEM}[\mathrm{PC}]$；$\mathrm{OldPC} \gets \mathrm{PC}$；$\mathrm{PC} \gets \mathrm{PC} + 4$ | 存储器与 ALU 并行工作 |
| 2. 译码 | $A \gets R[\mathrm{rs1}]$；$B \gets R[\mathrm{rs2}]$；$\mathrm{ALUOut} \gets \mathrm{OldPC} + \mathrm{Imm}$ | ALU 预先计算转移目标 |

第 2 步中 ALU 本来空闲，于是不管指令是什么都先算出 $\mathrm{OldPC} + \mathrm{Imm}$：对分支和 `jal` 它是转移目标，对 `auipc` 它就是结果，对其他指令它被丢弃。这里必须用 OldPC 而不是 PC，因为 PC 在第 1 步已经变成 PC $+ 4$。此后各类指令的步骤不同：

| 指令类型 | 第 3 步 | 第 4 步 | 第 5 步 | 周期数 |
|---|---|---|---|---|
| R 型 | $\mathrm{ALUOut} \gets A \mathbin{\mathrm{op}} B$ | $R[\mathrm{rd}] \gets \mathrm{ALUOut}$ | | 4 |
| I 型算术 | $\mathrm{ALUOut} \gets A \mathbin{\mathrm{op}} \mathrm{Imm}$ | $R[\mathrm{rd}] \gets \mathrm{ALUOut}$ | | 4 |
| `lui` | $\mathrm{ALUOut} \gets \mathrm{Imm}$ | $R[\mathrm{rd}] \gets \mathrm{ALUOut}$ | | 4 |
| `auipc` | $R[\mathrm{rd}] \gets \mathrm{ALUOut}$ | | | 3 |
| `lw` | $\mathrm{ALUOut} \gets A + \mathrm{Imm}$ | $\mathrm{MDR} \gets \mathrm{MEM}[\mathrm{ALUOut}]$ | $R[\mathrm{rd}] \gets \mathrm{MDR}$ | 5 |
| `sw` | $\mathrm{ALUOut} \gets A + \mathrm{Imm}$ | $\mathrm{MEM}[\mathrm{ALUOut}] \gets B$ | | 4 |
| 分支 | 比较 $A$ 与 $B$，条件成立则 $\mathrm{PC} \gets \mathrm{ALUOut}$ | | | 3 |
| `jal` | $\mathrm{PC} \gets \mathrm{ALUOut}$；$R[\mathrm{rd}] \gets \mathrm{PC}$ | | | 3 |
| `jalr` | $\mathrm{ALUOut} \gets A + \mathrm{Imm}$ | $\mathrm{PC} \gets \mathrm{ALUOut}$；$R[\mathrm{rd}] \gets \mathrm{PC}$ | | 4 |

几点说明：

- `jal` 与 `jalr` 的最后一步在同一个时钟边沿写 PC 和 rd。写入 rd 的是边沿之前 PC 的值，即 OldPC $+ 4$，正是返回地址；这依赖于**边沿触发**的时钟方法。
- `jalr` 的目标要用 rs1 的值，它在第 2 步结束时才进入 A，所以比 `jal` 多一步；`jalr` 的 rd 与 rs1 相同时也没有问题，因为 A 中已保存了旧值。
- 每一步至多使用存储器、寄存器堆和 ALU 各一次，因此一个存储器、一个 ALU 就够了。

**例 7.4.1** 地址 `0x100` 处的指令 `lw x5, 8(x6)` 执行前，$R[\mathrm{x6}] = \mathtt{0x2000}$，$\mathrm{MEM}[\mathtt{0x2008}] = 42$。逐周期的寄存器变化（每行是该周期末的时钟边沿写入的值）：

| 周期 | 步骤 | 写入的值 |
|---|---|---|
| 1 | 取指 | IR $=$ `lw x5, 8(x6)`，OldPC $=$ `0x100`，PC $=$ `0x104` |
| 2 | 译码 | A $=$ `0x2000`；B $=$ $R[\mathrm{x8}]$（I 型指令的 rs2 位段是立即数的低 5 位 $01000_2$，读出的值无用）；ALUOut $=$ `0x108`（无用） |
| 3 | 算地址 | ALUOut $=$ `0x2008` |
| 4 | 读存储器 | MDR $= 42$ |
| 5 | 写回 | $R[\mathrm{x5}] = 42$ |

第 2 步的 B 和 ALUOut 是无用的，但读出它们没有害处：数据通路对所有指令做同样的事，只有写使能决定哪些结果被保留，这与单周期处理器读出无用的 rs2 是同一个道理（[4.10.6](/4.10.6#sec-6.3.1)）。

## 7.5. 控制器的组成与主控制器

### 7.5.1. 控制器的组成

控制器的功能是控制指令的执行过程：按程序设定的次序自动地连续执行指令，并正确地分步完成每条指令规定的功能（取指令、分析指令、执行指令）；具体地说，就是在每个步骤向各功能部件提供它们协调运行所需要的控制信号。控制器由以下几部分组成：

1. **程序计数器** PC：存放指令地址，能够自增或接收新值；
2. 指令寄存器 IR：存放指令内容，即操作码与操作数地址；
3. 指令执行步骤的标记电路（节拍发生器、状态寄存器）：指明每条指令当前处于哪一步以及各步骤的先后次序；
4. 控制信号产生电路：根据指令和当前步骤给出各部件所需的控制信号；
5. 时钟源与启停控制电路。

设计多周期控制器的步骤是：确定数据通路；划分指令的执行步骤（画出指令流程图）；安排每条指令每一步的功能并列出相应的控制信号（指令流程表，即上一节的两张表）；为执行步骤设计状态机；为每个控制信号设计产生逻辑。

### 7.5.2. 主控制器的有限状态机

把 §7.4 的步骤表变成状态：前两步是所有指令共用的状态，之后按操作码转入不同的分支，每条指令的最后一步回到取指状态。每个状态的控制信号只取决于状态本身，因此主控制器是一个 **Moore 机**。

```mermaid
stateDiagram-v2
  direction TB
  S0: S0 取指
  S1: S1 译码
  S2: S2 算地址
  S3: S3 读存储器
  S4: S4 写回 MDR
  S5: S5 写存储器
  S6: S6 R 型运算
  S7: S7 写回 ALUOut
  S8: S8 I 型运算
  S9: S9 分支
  S10: S10 跳转
  S11: S11 lui
  [*] --> S0: 复位
  S0 --> S1
  S1 --> S2: lw、sw、jalr
  S1 --> S6: R 型
  S1 --> S8: I 型算术
  S1 --> S11: lui
  S1 --> S7: auipc
  S1 --> S9: 分支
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

各状态的操作和控制信号如下。只列出取值有意义的信号：写使能（PCWrite、Branch、OldPCWrite、MemWrite、IRWrite、RegWrite）未列出即为 $0$，多路选择信号未列出即为**无关项**。

| 状态 | 操作 | 控制信号 |
|---|---|---|
| S0 取指 | $\mathrm{IR} \gets \mathrm{MEM}[\mathrm{PC}]$，$\mathrm{OldPC} \gets \mathrm{PC}$，$\mathrm{PC} \gets \mathrm{PC} + 4$ | IorD $= 0$，IRWrite，OldPCWrite，ALUSrcA $= 0$，ALUSrcB $= 1$，ALUOp $= 0$，PCSrc $= 0$，PCWrite |
| S1 译码 | $A, B \gets R[\mathrm{rs1}], R[\mathrm{rs2}]$，$\mathrm{ALUOut} \gets \mathrm{OldPC} + \mathrm{Imm}$ | ALUSrcA $= 1$，ALUSrcB $= 2$，ALUOp $= 0$ |
| S2 算地址 | $\mathrm{ALUOut} \gets A + \mathrm{Imm}$ | ALUSrcA $= 2$，ALUSrcB $= 2$，ALUOp $= 0$ |
| S3 读存储器 | $\mathrm{MDR} \gets \mathrm{MEM}[\mathrm{ALUOut}]$ | IorD $= 1$ |
| S4 写回 MDR | $R[\mathrm{rd}] \gets \mathrm{MDR}$ | WBSel $= 1$，RegWrite |
| S5 写存储器 | $\mathrm{MEM}[\mathrm{ALUOut}] \gets B$ | IorD $= 1$，MemWrite |
| S6 R 型运算 | $\mathrm{ALUOut} \gets A \mathbin{\mathrm{op}} B$ | ALUSrcA $= 2$，ALUSrcB $= 0$，ALUOp $= 2$ |
| S7 写回 ALUOut | $R[\mathrm{rd}] \gets \mathrm{ALUOut}$ | WBSel $= 0$，RegWrite |
| S8 I 型运算 | $\mathrm{ALUOut} \gets A \mathbin{\mathrm{op}} \mathrm{Imm}$ | ALUSrcA $= 2$，ALUSrcB $= 2$，ALUOp $= 2$ |
| S9 分支 | 若 taken，$\mathrm{PC} \gets \mathrm{ALUOut}$ | ALUSrcA $= 2$，ALUSrcB $= 0$，ALUOp $= 1$，PCSrc $= 1$，Branch |
| S10 跳转 | $\mathrm{PC} \gets \mathrm{ALUOut}$，$R[\mathrm{rd}] \gets \mathrm{PC}$ | PCSrc $= 1$，PCWrite，WBSel $= 2$，RegWrite |
| S11 lui | $\mathrm{ALUOut} \gets \mathrm{Imm}$ | ALUSrcB $= 2$，ALUOp $= 3$ |

`jalr` 的地址计算与 `lw`、`sw` 相同，最后一步与 `jal` 相同，所以它不需要自己的状态。与单周期控制器一样，写使能绝不能是无关项。遇到无法识别的操作码时，S1 应转入异常处理（[4.10.10](/4.10.10)）；这里暂时让它回到 S0。

## 7.6. 硬连线控制器

**定义 7.6.1（硬连线控制器）** 用组合逻辑电路，根据指令的内容（IR 中的操作码等）、当前的执行步骤（状态或节拍）以及条件信号直接产生各控制信号的控制器称为**硬连线控制器**，也称组合逻辑控制器。

硬连线控制器由 PC、IR、节拍发生器（状态寄存器）和控制信号产生部件四部分组成。每个控制信号都可以写成

$$
\text{信号}_i = f_i(\text{指令内容}, \text{执行步骤}, \text{条件}),
$$
通常是一个与-或两级逻辑表达式。对上一节的状态机，它就是有限状态机的标准实现：状态寄存器、次态逻辑（输入为现态与操作码）和输出逻辑（输入只有现态）。

**例 7.6.1** 用**独热码**为 12 个状态编码（状态 $S_k$ 对应触发器 $s_k$），输出逻辑就是各状态的"或"。由上一节的表：

$$
\begin{aligned}
\mathrm{RegWrite} &= s_4 + s_7 + s_{10}, &\quad \mathrm{IorD} &= s_3 + s_5, \\
\mathrm{PCWrite} &= s_0 + s_{10}, & \mathrm{PCSrc} &= s_9 + s_{10}, \\
\mathrm{ALUSrcA}[1] &= s_2 + s_6 + s_8 + s_9, & \mathrm{ALUSrcA}[0] &= s_1 .
\end{aligned}
$$
次态逻辑同样是"与-或"式，例如 $s_3$ 的次态为 $s_3^{+} = s_2 \cdot \mathrm{isLoad}$，$s_{10}^{+} = s_1 \cdot \mathrm{isJal} + s_2 \cdot \mathrm{isJalr}$，$s_0^{+} = s_4 + s_5 + s_7 + s_9 + s_{10}$，其中 $\mathrm{isLoad}$ 等是对操作码的译码。

:::

用 SystemVerilog 描述时，次态逻辑与输出逻辑各写成一个 `always_comb` 块，综合工具会选择状态编码并化简逻辑：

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

控制逻辑也可以用 **ROM** 实现：把现态和操作码作为地址，把控制信号和次态作为存储的字。32 位 RISC-V 指令的 opcode 最低两位恒为 $11$，只需用 inst[6:2] 这 5 位；状态 4 位，地址共 9 位。控制信号中 8 个是 1 位的（PCWrite、Branch、OldPCWrite、IorD、MemWrite、IRWrite、RegWrite、PCSrc），4 个是 2 位的，共 16 位，加上 4 位次态，ROM 的容量为 $2^9 \times 20 = 10\,240$ 位。由于 Moore 机的输出只取决于现态，同一组控制信号在 ROM 中重复了 $2^5$ 次；把它拆成两个 ROM，输出 ROM 为 $2^4 \times 16 = 256$ 位，次态 ROM 为 $2^9 \times 4 = 2\,048$ 位，合计 $2\,304$ 位，不到原来的四分之一。次态 ROM 中仍有大量重复（只有 S1、S2 的次态与操作码有关），用 **PLA** 只实现真正需要的乘积项会更小。

硬连线控制器速度快，适合指令格式规整、执行步骤少的 RISC 处理器；缺点是逻辑不规整，指令系统复杂时设计和验证都很困难，修改或扩展指令都要重新设计电路。

## 7.7. 微程序控制器

### 7.7.1. 基本概念

1951 年，Wilkes 提出了另一种实现控制器的方法：既然每个步骤的控制信号是一组确定的 0 和 1，就把它们存进一个存储器，执行一条指令就是依次读出这条指令各步骤的控制字。控制器的设计于是变成了编写一段"程序"，这就是微程序控制。

**定义 7.7.1（微操作）** 控制器发给数据通路的一个控制信号称为**微命令**；数据通路在微命令作用下完成的最基本的操作（如打开一个多路选择器的某一路、写入一个寄存器）称为**微操作**。

**定义 7.7.2（微指令与微程序）** 在一个时钟周期内同时发出的一组微命令，连同确定下一条微指令地址的信息，编码成的一个控制字称为**微指令**；完成一条机器指令（或取指令等公共步骤）的微指令序列称为一段**微程序**。

**定义 7.7.3（微程序控制器）** 把全部微程序存放在**控制存储器**中、根据微地址逐条读出微指令并由它产生控制信号的控制器称为**微程序控制器**。

微程序控制器由以下部分组成：

1. 控制存储器：通常是 ROM，存放全部微程序，用微地址访问；
2. 微指令寄存器：保存当前读出的微指令，其控制字段送往各部件，顺序控制字段送下地址逻辑；
3. 下地址逻辑（微地址形成电路）：根据微指令的顺序控制字段、指令的操作码和条件信号决定下一条微指令的地址；其中"映射"根据操作码给出该指令微程序第一条微指令的地址；
4. 与硬连线控制器相同的 PC、IR 和时钟。

微程序与状态机是同一件事的两种写法：一条微指令对应一个状态，控制字段就是该状态的输出，顺序控制字段就是次态函数。区别在于次态的表示：状态机用任意的逻辑函数，微程序则让大多数状态"顺序执行"或跳到固定的地址，只在少数状态按操作码分支。

### 7.7.2. 微指令格式与微程序

把 §7.5 的状态机写成微程序。每条微指令分为若干字段，每个字段控制数据通路的一部分：

| 字段 | 位数 | 取值与含义 |
|---|---|---|
| ALU | 2 | Add（ALUOp $= 0$）、Cmp（$1$）、Func（$2$）、PassB（$3$） |
| SRC1 | 2 | PC、OldPC、A（ALUSrcA） |
| SRC2 | 2 | B、4、Imm（ALUSrcB） |
| 寄存器 | 2 | 空、写 ALUOut、写 MDR、写 PC（RegWrite 与 WBSel） |
| 存储器 | 2 | 空、读 PC（同时写 IR 与 OldPC）、读 ALUOut、写 ALUOut（IorD、MemWrite、IRWrite、OldPCWrite） |
| PC 写 | 2 | 空、写 ALU 结果、条件写 ALUOut、写 ALUOut（PCWrite、Branch、PCSrc） |
| 顺序控制 | 2 | Next（用下地址字段）、Dispatch 1、Dispatch 2 |
| 下地址 | 4 | 顺序控制为 Next 时的下一条微指令地址 |

微程序如下（空格表示该字段为空或无关）：

| 地址 | 标号 | ALU | SRC1 | SRC2 | 寄存器 | 存储器 | PC 写 | 顺序 |
|---|---|---|---|---|---|---|---|---|
| 0 | Fetch | Add | PC | 4 | | 读 PC | ALU | Next 1 |
| 1 | Decode | Add | OldPC | Imm | | | | Dispatch 1 |
| 2 | MemAdr | Add | A | Imm | | | | Dispatch 2 |
| 3 | MemRead | | | | | 读 ALUOut | | Next 4 |
| 4 | MemWB | | | | 写 MDR | | | Next 0 |
| 5 | MemWrite | | | | | 写 ALUOut | | Next 0 |
| 6 | ExecR | Func | A | B | | | | Next 7 |
| 7 | ALUWB | | | | 写 ALUOut | | | Next 0 |
| 8 | ExecI | Func | A | Imm | | | | Next 7 |
| 9 | Branch | Cmp | A | B | | | 条件写 ALUOut | Next 0 |
| 10 | Jump | | | | 写 PC | | 写 ALUOut | Next 0 |
| 11 | Lui | PassB | | Imm | | | | Next 7 |

两张分派表（dispatch table，即"映射"）以 opcode 的 inst[6:2] 为地址：

| 指令 | Dispatch 1 | Dispatch 2 |
|---|---|---|
| `lw` | 2（MemAdr） | 3（MemRead） |
| `sw` | 2（MemAdr） | 5（MemWrite） |
| `jalr` | 2（MemAdr） | 10（Jump） |
| R 型 | 6（ExecR） | |
| I 型算术 | 8（ExecI） | |
| `lui` | 11（Lui） | |
| `auipc` | 7（ALUWB） | |
| 分支 | 9（Branch） | |
| `jal` | 10（Jump） | |

微指令的地址恰好就是状态编号。这样的微指令宽 18 位，控制存储器共 $12 \times 18 = 216$ 位，另加两张 $2^5 \times 4$ 位的分派表；想增加一条指令，只需写几条新的微指令、改一下分派表，而不必重新设计逻辑。

### 7.7.3. 微地址的形成

下一条微指令的地址有几种形成方式：

- 计数器方式（增量方式）：用微程序计数器 μPC，顺序执行时 μPC $+ 1$，需要转移时由微指令给出转移地址。微指令短，但转移不灵活。
- 断定方式（下地址字段方式）：每条微指令都带下地址字段，直接给出后继地址，如上面的 Next。转移灵活，但微指令变长。
- 多路转移：根据操作码（分派表、映射 ROM）或条件信号（如 taken、Zero）从几个候选地址中选择一个，相当于微程序中的条件分支。

实际的微程序控制器把它们结合起来：大多数微指令顺序执行或跳回取指，译码等少数地方按操作码多路转移。

### 7.7.4. 水平型与垂直型微指令

按字段的编码方式，微指令分为两类：

| | 水平型微指令 | 垂直型微指令 |
|---|---|---|
| 编码 | 每个微命令一位（直接控制），或分成少数几个互斥的字段 | 像机器指令一样用微操作码编码，一条微指令只完成一两个微操作 |
| 宽度 | 宽（几十到上百位） | 窄（十几位） |
| 并行性 | 一条微指令同时发出许多微命令 | 低，实现一条机器指令需要更多微指令 |
| 速度 | 快，读出即用 | 慢，要先对字段译码 |
| 微程序 | 短，但编写需要了解数据通路的细节 | 长，编写较容易 |

上面的格式是字段编码的水平型微指令：把互斥的微命令（例如 ALUSrcA 的三种取值）编在一个字段中，宽度从直接控制的 22 位（16 个控制位 $+$ 2 位顺序控制 $+$ 4 位下地址）压缩到 18 位，代价是每个字段要经过一个小的译码器。

### 7.7.5. 两种控制器的比较与微程序的地位

| | 硬连线控制器 | 微程序控制器 |
|---|---|---|
| 实现 | 组合逻辑（门、PLA） | 控制存储器（ROM）$+$ 下地址逻辑 |
| 速度 | 快 | 较慢：每步都要读一次控制存储器 |
| 规整性 | 不规整，难以设计和验证 | 规整，设计像编程 |
| 修改与扩展 | 要重新设计电路 | 改写微程序即可 |
| 适用 | 指令简单、步骤少（RISC） | 指令复杂、步骤多（CISC） |

微程序控制在 1960—1970 年代成为主流。IBM System/360（1964）的大多数型号用微程序在快慢、价格差别很大的硬件上实现了同一套指令系统，这正是**指令集体系结构**与实现分离的思想（[4.10.1](/4.10.1)）；DEC 的 VAX 等复杂指令系统也依赖大量的微码。1980 年代，存储器变得便宜而指令 Cache 足够快，**精简指令集计算机**的设计者认为与其让硬件解释复杂指令，不如让编译器直接生成简单指令，于是 RISC 处理器普遍采用硬连线控制（[4.10.2](/4.10.2)）。今天的 x86 处理器两者兼用：常见指令由硬件译码器直接译成类似 RISC 的微操作（μop）送入流水线，少数复杂指令（如字符串操作、`cpuid`）才从微码 ROM 中按序读出微操作。微码还可以在开机时由 BIOS 或操作系统加载补丁，用于修正处理器的设计错误，2018 年起针对 Spectre 等安全漏洞的部分缓解措施就是以微码更新的形式发布的。

## 7.8. 多周期处理器的性能

多周期处理器的 CPU 时间仍是指令数 $\times$ **CPI** $\times$ **时钟周期**，但现在 CPI 大于 1，是各类指令周期数的加权平均（式 (1.2)），而时钟周期由最长的步骤决定。

**例 7.8.1** 沿用例 6.5.1 的部件延迟：$t_{\mathrm{pcq}} = 30\,\mathrm{ps}$，存储器 $200\,\mathrm{ps}$，寄存器堆读 $100\,\mathrm{ps}$，立即数生成 $50\,\mathrm{ps}$，多路选择器 $20\,\mathrm{ps}$，ALU $150\,\mathrm{ps}$，$t_{\mathrm{su}} = 20\,\mathrm{ps}$。各步骤的最长路径为：

| 步骤 | 路径 | 延迟 |
|---|---|---|
| 访问存储器（取指、读写数据） | PC 或 ALUOut → IorD → 存储器 → IR 或 MDR | $30 + 20 + 200 + 20 = 270\,\mathrm{ps}$ |
| 译码时计算 OldPC $+$ Imm | IR → ImmGen → ALUSrcB → ALU → ALUOut | $30 + 50 + 20 + 150 + 20 = 270\,\mathrm{ps}$ |
| ALU 运算 | A、B → ALUSrcA/B → ALU → ALUOut | $30 + 20 + 150 + 20 = 220\,\mathrm{ps}$ |
| 取指时计算 PC $+ 4$ | PC → ALUSrcA → ALU → PCSrc → PC | $30 + 20 + 150 + 20 + 20 = 240\,\mathrm{ps}$ |
| 读寄存器 | IR → 寄存器堆 → A、B | $30 + 100 + 20 = 150\,\mathrm{ps}$ |
| 写寄存器 | ALUOut、MDR 或 PC → WBSel → 寄存器堆 | $30 + 20 + 20 = 70\,\mathrm{ps}$ |

时钟周期 $T_{\mathrm{c}} = 270\,\mathrm{ps}$。按例 6.5.2 的指令比例（`lw` $25\%$、`sw` $10\%$、算术逻辑 $45\%$、分支 $15\%$、跳转 $5\%$，跳转按 `jal` 计 3 个周期），

$$
\mathrm{CPI} = 0.25 \times 5 + 0.10 \times 4 + 0.45 \times 4 + 0.15 \times 3 + 0.05 \times 3 = 4.05 ,
$$
平均每条指令 $4.05 \times 270 \approx 1094\,\mathrm{ps}$，比单周期处理器的 $740\,\mathrm{ps}$ 还慢约 $48\%$。

:::

这个结果说明，多周期处理器并不一定比单周期处理器快。原因有二：一是步骤不平衡，ALU 运算只需 $220\,\mathrm{ps}$、写寄存器只需 $70\,\mathrm{ps}$，却都要占满 $270\,\mathrm{ps}$ 的周期；二是每个步骤都要付出一次寄存器的开销 $t_{\mathrm{pcq}} + t_{\mathrm{su}} = 50\,\mathrm{ps}$，一条 `lw` 付五次，而单周期只付一次。例 7.1.1 的估算忽略了这些开销，并且假定每条指令可以恰好用它需要的时间，所以显得乐观。多周期处理器真正的好处在于：

- 硬件更省：一个存储器、一个 ALU，没有额外的加法器和比较器；
- 长延迟的操作不再拖慢所有指令：乘除法、浮点运算可以占用多个周期，而时钟周期不变；
- 步骤化的执行为微程序控制和流水线打下了基础。

**例 7.8.2** 在例 7.8.1 的指令系统中加入乘法指令 `mul`，设组合乘法器的延迟为 $1\,200\,\mathrm{ps}$，程序中 $2\%$ 的指令是 `mul`（从算术逻辑指令中划出，后者降为 $43\%$）。单周期处理器的关键路径变为

$$
30 + 200 + 100 + 20 + 1\,200 + 20 + 20 = 1\,590\,\mathrm{ps},
$$
所有指令都按这个周期执行。多周期处理器把乘法拆成 6 个各约 $200\,\mathrm{ps}$ 的步骤（例如每步累加几个部分积的迭代乘法器，[4.10.5](/4.10.5)），使每步加上寄存器开销不超过 $270\,\mathrm{ps}$；`mul` 共需 $2 + 6 + 1 = 9$ 个周期，时钟周期不变：

$$
\mathrm{CPI} = 0.25 \times 5 + 0.10 \times 4 + 0.43 \times 4 + 0.02 \times 9 + 0.15 \times 3 + 0.05 \times 3 = 4.15 ,
$$
平均每条指令 $4.15 \times 270 \approx 1\,121\,\mathrm{ps}$，比单周期处理器快 $1\,590 / 1\,121 \approx 1.42$ 倍。

:::

多周期处理器的另一个弱点是部件的利用率仍然不高：任一时刻只有一个步骤在工作，存储器忙时 ALU 闲，ALU 忙时存储器闲。既然指令已经分成了步骤，自然的想法是让不同指令的不同步骤同时进行，这就是下一章的流水线。

## 小结

| 主题 | 要点 |
|---|---|
| 单周期的局限 | 时钟周期由最慢的指令决定；部件不能复用；利用率低 |
| 多周期的思想 | 每步一个周期、各步延迟平衡、每步用一个主要部件；内部寄存器 IR、OldPC、A、B、ALUOut、MDR 保存中间结果 |
| 数据通路 | 一个存储器（IorD 选地址）、一个 ALU（ALUSrcA、ALUSrcB 选输入，兼作 PC 加法器、比较器）；PCSrc、WBSel |
| 分步执行 | 取指、译码（预先算 OldPC $+$ Imm）为公共步骤；分支、`jal`、`auipc` 3 个周期，R 型、I 型、`sw`、`jalr`、`lui` 4 个，`lw` 5 个 |
| 主控制器 | Moore 型有限状态机，12 个状态；控制信号只取决于状态，次态取决于状态与操作码 |
| 硬连线控制器 | 信号 $= f$(指令, 步骤, 条件)；用门、ROM（$2^9 \times 20$ 位，拆分后 $2\,304$ 位）或 PLA 实现；快但不规整 |
| 微程序控制器 | 微命令、微操作、微指令、微程序、控制存储器；下地址字段与分派表；水平型与垂直型；规整、易修改，用于 CISC，今天的 x86 仍保留微码 |
| 性能 | CPI 为加权平均（例中 4.05），$T_{\mathrm{c}}$ 由最长步骤决定（270 ps）；因步骤不平衡和寄存器开销，不一定比单周期快，但在有长延迟操作时有优势 |

## 思考题

1. 多周期处理器为什么需要 OldPC？如果取消 OldPC，改为在译码周期再计算 PC $+ 4$，会有什么问题？

   **答** 取指周期已经把 PC 改成了 PC $+ 4$，而分支、`jal`、`auipc` 的目标是相对于本条指令的地址计算的，必须保存旧的 PC。另一种做法是取指时不更新 PC，到译码周期再用 ALU 计算 PC $+ 4$；但译码周期的 ALU 要用来预先计算转移目标，两者冲突，只能再加一个周期或一个加法器。也可以在译码周期计算 $\mathrm{PC} - 4 + \mathrm{Imm}$，即把 $-4$ 并入立即数，但这需要额外的加法；保存 OldPC 只需一个寄存器，最简单。

2. 用例 7.1.1 的部件延迟（存储器、ALU $2\,\mathrm{ns}$，寄存器堆 $1\,\mathrm{ns}$，不计寄存器开销）和指令比例（`lw` $25\%$、`sw` $10\%$、算术逻辑 $45\%$、分支与跳转 $20\%$），比较单周期与本章的多周期处理器执行 100 条指令的时间。

   **答** 单周期：$100 \times 8 = 800\,\mathrm{ns}$。多周期的时钟周期由最长的步骤（存储器或 ALU）决定，为 $2\,\mathrm{ns}$；分支与跳转按 3 个周期计，$\mathrm{CPI} = 0.25 \times 5 + 0.10 \times 4 + 0.45 \times 4 + 0.20 \times 3 = 4.05$，执行时间 $100 \times 4.05 \times 2 = 810\,\mathrm{ns}$，略慢于单周期。原因是读寄存器、写寄存器的步骤只需 $1\,\mathrm{ns}$，却各占用一个 $2\,\mathrm{ns}$ 的周期，`lw` 的 5 个周期中有 $2\,\mathrm{ns}$ 是浪费的。这说明多周期设计的关键是步骤的平衡；实际的多周期处理器的优势来自共享硬件和支持长延迟操作（例 7.8.2），而不是这样的简单指令。

3. 能否把 `lw` 的第 4、5 步（读存储器、写回 MDR）合并为一步，使 `lw` 只需 4 个周期？在例 7.8.1 的延迟下这样做是否划算？

   **答** 合并后的路径是 ALUOut → IorD → 存储器 → WBSel → 寄存器堆，延迟 $30 + 20 + 200 + 20 + 20 = 290\,\mathrm{ps}$，超过了 $270\,\mathrm{ps}$。若保持 `lw` 为 5 个周期，$T_{\mathrm{c}} = 270\,\mathrm{ps}$、CPI $= 4.05$，每条指令 $1\,094\,\mathrm{ps}$；若合并，$T_{\mathrm{c}} = 290\,\mathrm{ps}$、CPI $= 4.05 - 0.25 = 3.80$，每条指令 $1\,102\,\mathrm{ps}$。两者几乎相同，后者略慢，因为周期的延长影响所有指令，而节省的周期只属于 $25\%$ 的指令。

4. 为主控制器增加对 `slli`、`srli`、`srai` 的支持需要修改哪些地方？增加乘法指令 `mul`（R 型，5 个周期的乘法）呢？

   **答** 移位立即数指令属于 I 型算术指令（opcode `0010011`），走 S1 → S8 → S7，只需 ALU 译码器在 funct3 为 `101` 时用 inst[30] 区分逻辑与算术右移（[4.10.6](/4.10.6#sec-6.4.2)），主控制器不变。`mul` 的 opcode 与 R 型相同，用 funct7 $= 0000001$ 区分，因此次态逻辑要看 funct7：从 S1 转入新的乘法状态 M1，经 M1—M5 五个状态（每个状态让乘法器完成一步，结果最终写入 ALUOut 或乘法器的结果寄存器）后转入 S7 写回。用微程序实现时，只需增加 5 条微指令，并在分派表中把 `mul` 映射到 M1（分派表的地址要扩展以包含 funct7 的这一位）。

5. 若采用直接控制的水平型微指令，§7.7.2 的微程序需要多大的控制存储器？若把控制存储器的容量限制为 $12$ 个字，但每个字只允许 8 位宽，应怎样设计微指令？

   **答** 直接控制时每条微指令有 16 个控制位、2 位顺序控制和 4 位下地址，共 22 位，控制存储器为 $12 \times 22 = 264$ 位。限制为 8 位宽时只能采用垂直型微指令：例如用 3 位微操作码表示"ALU 运算""访存""写寄存器""写 PC""分派"等几类微操作，其余 5 位作为操作数字段（选择源、目的或下地址）。一个原来的状态往往要拆成几条垂直型微指令，例如取指要分别完成读存储器写 IR、ALU 计算 PC $+ 4$ 写 PC 两件事，于是 12 个字装不下整个微程序，执行每条指令的周期数也会增加。这说明垂直型微指令以速度换取了控制存储器的宽度。

6. 为什么今天的 x86 处理器仍然保留微码，而 RISC-V 处理器一般不用？

   **答** x86 的指令系统要与几十年前的软件兼容，其中有许多复杂、少用的指令（字符串操作、`cpuid`、某些系统指令），用硬件逐条实现代价很高；把它们写成微码既节省硬件，又可以在出厂后用微码补丁修正设计错误和安全漏洞。常用指令则由硬件直接译成微操作，不经过微码 ROM，所以微码并不拖慢常见情况。RISC-V 的指令简单规整，每条都能直接译码成数据通路的控制信号，硬连线控制已经足够；它的复杂功能（如未对齐访问、某些特权操作）可以交给软件的异常处理程序完成。
