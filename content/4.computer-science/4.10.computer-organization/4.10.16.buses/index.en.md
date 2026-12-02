---
title: Buses
description: The concept, advantages, and bottlenecks of buses; single-bus, dual-bus, and three-bus structures and the evolution of x86 platform interconnects; bus composition, classification, and the layers of a bus standard; masters, slaves, and bus transactions; centralized and distributed arbitration; synchronous, asynchronous (fully interlocked handshake), and semi-synchronous timing; deriving a valid/ready handshake from the needs of memory access and moving on to Wishbone, address decoding and multiplexing, and a comparison with AXI; wider buses, burst transfers, and split transactions; PCI as a historical standard; serial point-to-point PCIe (lanes, layers, generations 1.0-7.0, PAM4/FLIT), CXL, and UCIe.
source_hash: 0ccce6aad926
---

Once the processor, the memory, and the input/output devices have each been designed, they must still be connected so that they can exchange information. The most economical way to connect them is to let several components share one set of wires and agree on common communication rules; this is the bus. This chapter first discusses the concept, structure, and classification of buses, and then the two central problems in bus design: who uses the bus when several devices want it at the same time (**bus arbitration**), and how the two parties determine the moment of each communication step (timing). Starting from the memory-access needs of a processor, we then design a simple bus protocol step by step and map it onto the Wishbone bus used in the lab system (which connects the processor, an SRAM controller, and a serial port into a computer in [4.10.19](/4.10.19)). Finally we discuss ways to improve bus performance and the shift from the parallel shared bus (PCI) to serial point-to-point links (PCIe). The DMA of the next chapter uses the **bus master** and arbitration introduced here; the interfaces of secondary storage (SATA, NVMe) are in [4.10.15](/4.10.15), and serial interfaces such as USB are in [4.10.18](/4.10.18).

## 16.1. The Concept of a Bus

**Definition 16.1.1 (Bus)** A set of signal lines in a computer that is shared by several components and used to transfer information between them, together with the protocol that specifies how communication on these lines takes place, is called a **bus**.

The word "bus" is borrowed from the omnibus: many passengers share one route. Attaching the processor, the memory, and the various I/O devices to a bus has several benefits:

- It solves the problem of the "miscellany" of peripherals: as long as they obey the same bus standard, new devices are easy to attach, and devices using the same standard can be used across different computers.
- It lowers cost: one set of wires is shared by several devices, so there is no need to wire every pair of components separately (connecting $n$ components pairwise takes $n(n-1)/2$ sets of wires).
- It simplifies design: a bus is a functional abstraction, and each component only has to implement the bus interface without caring about the internal structure of the others. The bus is also a basic tool for building complex systems.

The drawbacks of a bus come from the same sharing:

- It easily becomes a bottleneck: only one device can transmit at a time, so the **bandwidth** of the bus limits the **throughput** of the whole system.
- Its speed is limited by physical factors: the maximum speed of a bus depends on its length (signal propagation time, reflections), the number of devices attached (each load adds capacitance and slows the edges), and the characteristics of the devices (devices with very different latencies and data rates are hard to serve with one timing scheme).

When several devices share one signal line, only one driver may be active at a time and the outputs of all the others must be in the high-impedance state; this is implemented with **tri-state buffers**. Request lines that several devices may pull low, and **interrupt** lines, are connected by an open-drain "wired-AND" ([4.9.3](/4.9.3#sec-3.5)).

## 16.2. Bus Structures

### 16.2.1. Single-Bus, Dual-Bus, and Three-Bus Structures

| Structure | Connection | Advantage | Drawback | Example |
|---|---|---|---|---|
| Single bus | The processor, **main memory**, and I/O devices all attach to one **system bus** | Simple, low cost, easy to extend | Processor-memory traffic and I/O traffic compete for the same bus; slow, and the bus is a bottleneck | Unibus of the PDP-11, ISA bus of the early IBM PC |
| Dual bus | A processor-memory bus connects the processor and the memory; an I/O bus attaches to the processor-memory bus through a bus adapter (bridge) | The processor's memory accesses are not disturbed by slow I/O | The adapter adds latency and cost | Apple Macintosh II: NuBus connects the processor, memory, and a few I/O devices, and a SCSI bus connects the rest |
| Three buses | A processor-memory bus; a backplane (motherboard) bus attached to it through a bridge; various I/O buses attached to the backplane bus | Greatly reduces the load of the processor-memory bus | Many layers, complex structure | PCs of the 2000s |

The common trend of these three structures is to layer the components by speed: the fastest processor-memory path is kept as short and dedicated as possible, slow I/O devices hang on farther, more general buses, and the layers are linked by bridges.

### 16.2.2. Evolution of the x86 Platform

An x86 computer of the 2000s was a typical layered structure. The processor was connected through the front-side bus (FSB) to the northbridge (memory controller hub), which contained the memory controller and the graphics interface; the northbridge was connected in turn to the southbridge (I/O controller hub), on which hung the PCI bus, USB, the hard disk interface, sound, and network cards. Every memory access by every processor went through the shared front-side bus and the northbridge.

```mermaid
flowchart TD
  CPU["Processor"] -- "Front-side bus (FSB)" --- NB["Northbridge: memory controller, graphics interface"]
  NB --- MEM["DDR main memory"]
  NB --- GPU["Graphics card (AGP / PCIe)"]
  NB -- "Dedicated link" --- SB["Southbridge: I/O controller"]
  SB --- PCI["PCI slots"]
  SB --- IO["USB, SATA, sound, network"]
```

From 2008 (Intel Nehalem; AMD had already done so with K8 in 2003), the memory controller was integrated into the processor chip and the front-side bus disappeared: in multi-socket servers the processors are interconnected by point-to-point QPI (later UPI), and the remaining functions of the northbridge were gradually absorbed into the processor. Today's platform has only two levels:

```mermaid
flowchart TD
  subgraph SOC["Processor chip (possibly composed of several chiplets)"]
    CORE["Processor cores and shared L3 cache"] --- IMC["Integrated memory controller"]
    CORE --- RC["PCIe root complex"]
  end
  IMC --- MEM["DDR5 main memory (several channels)"]
  RC -- "PCIe 5.0 ×16" --- GPU["Graphics card / accelerator"]
  RC -- "PCIe 5.0 ×4" --- SSD["NVMe SSD"]
  RC -- "DMI (Intel) or PCIe ×4 (AMD)" --- PCH["Chipset (PCH): more PCIe lanes, USB, SATA, network, audio"]
  SOC -- "UPI / Infinity Fabric (multi-socket servers)" --- CPU2["Another processor"]
```

Inside the processor chip, the cores, caches, memory controller, and I/O are connected by on-chip interconnects (ring buses, mesh networks, or the Infinity Fabric that AMD uses between chiplets). We can see that the physical "several devices sharing one set of wires" bus has retreated to the chip interior and to slow peripherals, and system-level connections have become a set of point-to-point links (Section 16.10); but the concepts of a bus (master and slave, transaction, arbitration, **handshake**) still apply.

## 16.3. Bus Composition and Classification

### 16.3.1. Signal Lines

The signal lines of a bus fall into three groups by function:

- Data lines: carry data between the source and the destination device; their width (8, 16, 32, 64 bits, ...) determines how many bits can be transferred at once.
- Address lines: indicate where the data comes from or goes to (a memory location address or an I/O port address); their width determines the addressable space. To save pins, the address lines and data lines can also time-share the same set of wires.
- Control lines: carry commands and status, indicate the type of the information on the data lines, and coordinate the actions of the parties: clock, reset, read/write command, transfer acknowledgment, bus request and grant, interrupt request and response, and so on.

In addition there are power and ground lines.

### 16.3.2. Classification

By the components they connect and their location, buses are classified as:

| Type | Connects | Characteristics | Example |
|---|---|---|---|
| On-chip bus | Processor cores, caches, on-chip memories, and peripheral controllers inside a chip | Highest speed, signals do not leave the chip | AMBA (AXI, AHB, APB), TileLink, Wishbone |
| Processor-memory bus | Processor and main memory | Dedicated, short, fast, optimized for the transfer of cache blocks | Front-side bus (obsolete), today's DDR memory channels |
| I/O bus | I/O devices | Industry standard, longer distance, must accommodate many kinds of devices, attached to the system through a bridge | PCI, PCIe, USB, SATA, SAS |
| Backplane (motherboard) bus | The cards on a motherboard or chassis backplane | Allows processors, memories, and I/O devices to be interconnected, low price | ISA, VME |

By the way data is transferred, buses are parallel or serial; by timing method, synchronous or asynchronous (Section 16.6).

### 16.3.3. Bus Standards

Devices from different companies must fit into the same computer, and computers from different companies must be able to use the same device; this calls for bus standards. A bus standard specifies four layers from the bottom up:

| Layer | What is specified |
|---|---|
| Mechanical (physical) characteristics | Shape, size, pin count, and arrangement of connectors; dimensions of cables and cards |
| Electrical characteristics | Signal levels, drive capability, termination, single-ended or differential |
| Signal and timing characteristics | The meaning and active level of each signal line, and the timing relations between signals (timing diagrams) |
| Transaction protocol | The sequence of events that completes one transfer: how to request, arbitrate, address, transfer data, acknowledge, and handle errors |

A standard is an abstract design, and it affects the price/performance, reliability, and **scalability** of a system. Historically important bus standards are ISA, EISA, PCI, AGP, and SCSI; today's mainstream are PCIe, USB, SATA/SAS, AMBA on chip, and the low-speed I²C and SPI.

## 16.4. Masters, Slaves, and Bus Transactions

**Definition 16.4.1 (Bus Master and Bus Slave)** A device that can obtain control of the bus and initiate bus transfers is called a **bus master**; a device that can only respond to a master's requests, passively receiving or providing data, is called a **bus slave**.

In recent standards, masters and slaves are also called initiator and target, or manager and subordinate. The processor and the DMA controller are typical masters, and memory is a typical slave; one device can also play both roles (such as a network card with DMA: a slave when configured by the processor, a master when it reads and writes main memory itself).

**Definition 16.4.2 (Bus Transaction)** A complete data transfer operation carried out between a master and a slave over the bus is called a **bus transaction**; it consists of two parts: issuing the command and address, and transferring the data.

The master is the initiator of a transaction: it issues the command (read or write) and the address. The slave is the responder: in a read transaction it delivers data to the master, and in a write transaction it receives the data sent by the master. A bus protocol is the set of rules that specifies the order and timing requirements of the events in a bus transaction.

Only masters can initiate transactions and slaves only respond, which prevents several devices from driving the bus at the same time. The simplest design lets the processor be the only master, so that all bus transactions are controlled by the processor. Its main drawback is that the processor is drawn into every bus transaction: even moving a block of data from disk into main memory must be done word by word by the processor (the programmed I/O of [4.10.17](/4.10.17)). Allowing several masters (such as a DMA controller) forces us to solve the next problem: who gets to use the bus.

## 16.5. Bus Arbitration

### 16.5.1. Basic Requirements

**Definition 16.5.1 (Bus Arbitration)** The process of deciding, by some rule, which of several masters that request the bus at the same time obtains control of it is called **bus arbitration**, and the component that makes the decision is called the arbiter.

The basic procedure of arbitration is: a master issues a bus request before using the bus; it may use the bus only after it has been granted; and when finished it notifies the arbiter to release the bus. The arbiter must balance two things:

- Priority: a device with higher priority should be served first (as an ambulance has priority on the road);
- Fairness: even the device with the lowest priority must not be excluded from the bus forever (it must not "starve").

By the location of the arbitration logic, arbitration is centralized (one bus arbiter decides for all, like a traffic officer directing an intersection) or distributed (no central arbiter, and each device decides by common rules, like vehicles at an intersection without police who first stop, make sure no one is coming, and then go); by policy it is fixed-priority or round-robin (rotating priority).

### 16.5.2. Centralized Arbitration

Centralized arbitration has three basic schemes. Let BR be the bus request, BG the bus grant, and BS bus busy.

Daisy chain (chain polling): all devices share one bus request line BR (wired-OR) and one bus busy line BS; the grant line BG starts at the arbiter and passes through the devices in turn. On receiving a request the arbiter issues BG, which is passed along device by device: a device without a request passes it on to the next, and a device with a request intercepts it, stops passing it down, asserts BS, and starts to use the bus. The closer a device is to the arbiter, the higher its priority.

```mermaid
flowchart LR
  A["Bus arbiter"] -- "BG" --> D1["Device 1 (highest)"] -- "BG" --> D2["Device 2"] -- "BG" --> D3["..."] -- "BG" --> DN["Device N (lowest)"]
  D1 & D2 & DN -. "BR (wired-OR), BS" .-> A
```

Counter-based polling: BR and BS are still shared, BG is removed, and a set of device address lines is used instead. After receiving a request the arbiter lets a counter count and broadcasts the count over the device address lines; the requesting device whose address equals the count asserts BS and obtains the bus, and counting stops. If the counter always starts from 0 the priority is fixed; if it continues from the last stopping point the priority is round-robin and all devices have equal chances; the initial count can also be set by a program.

Independent requests (centralized parallel arbitration): every device has its own pair of request line $\mathrm{BR}_i$ and grant line $\mathrm{BG}_i$ connected directly to the arbiter. Inside the arbiter a **priority encoder** or round-robin logic selects one of all the requests and grants only that one.

| Scheme | Control lines ($n$ devices) | Speed | Flexibility of priority | Sensitivity to faults |
|---|---|---|---|---|
| Daisy chain | 3 (BR, BG, BS) | Slow: BG is passed on level by level, the longer the chain the slower | Fixed, determined by position; low-priority devices may not get the bus for a long time | Sensitive to faults on the chain: if one device fails, the devices behind it get no grant |
| Counter-based polling | $2 + \lceil \log_2 n \rceil$ | Medium: limited by the counting speed | Flexible: fixed, round-robin, or program-set | Not sensitive |
| Independent requests | $2n$ (plus BS) | Fast: one priority decision | Most flexible: the arbiter can implement any algorithm | Not sensitive, but the arbiter and wiring are the most complex |

The daisy chain is simple, needs few lines, and makes it easy to add devices, but it cannot guarantee fairness, and the level-by-level passing of the grant signal also limits the bus speed. Independent requests are used in almost all processor-memory buses and in some high-speed I/O buses; in PCI, for example, every slot has its own REQ# and GNT#.

### 16.5.3. Distributed Arbitration

Distributed arbitration has no central arbiter; there are two common approaches:

- Self-selection: every device requesting the bus puts its identifier (priority) on shared arbitration lines, and each device compares the result on the lines with its own identifier and decides by itself whether it has won. The CAN bus and the I²C bus arbitrate bit by bit: the bus is an open-drain wired-AND, 0 is the "dominant" level, and any device sending 0 pulls the line low; the devices send their identifiers bit by bit at the same time and listen to the value on the line, and a device that sends 1 but reads 0 knows that a higher-priority competitor exists and withdraws at once. The device with the smallest identifier completes its transmission undisturbed, and the arbitration wastes no bus time.
- Collision detection: a device transmits directly when the bus is idle while listening at the same time; if a collision is detected (two devices transmitting together), each stops and waits a random time before retrying. Early shared-medium Ethernet (CSMA/CD) used this approach.

## 16.6. Bus Timing

Bus timing concerns what serves as the reference for deciding when the events on the bus take place.

**Definition 16.6.1 (Synchronous and Asynchronous Buses)** A bus whose control lines include a clock line, whose events are all referenced to this common clock, and whose protocol specifies in which clock cycle each step takes place, is called a **synchronous bus**. A bus that uses no common clock and in which each step is triggered by the completion signal of the previous step (through a handshake of request and acknowledge signals) is called an **asynchronous bus**.

### 16.6.1. Synchronous Buses

The protocol of a synchronous bus is stated in units of the **clock cycle**, for example "the signal telling whether the request is granted is available in the 5th clock cycle after the master makes the request". In the simplest synchronous protocol, the master sends the command and address in cycle 1, and the slave puts the data on the data lines after a fixed number of cycles. But even a processor-memory bus is more complicated than this: main memory needs a **response time**, and the time of different accesses is not necessarily the same. The typical solution is for the slave to tell the master with a Wait (or Ready) signal when the data is ready:

![Left: a read on a synchronous bus. The master sends the command and address in cycle 1; the slave inserts two wait cycles with Wait, and when ready the data is transferred in two consecutive beats on the bus clock. Right: a read on an asynchronous bus, where the three control lines ReadReq, Ack, and DataRdy carry out a fully interlocked handshake; the arrows and numbers are the 7 steps below, each triggered by a change in the other party's signal.](./plots/bus-timing.py)

The advantages of a synchronous bus are simple logic and high speed: each device only has to sample at clock edges, and the interface can be implemented with a simple **finite-state machine**. Its drawbacks are that all devices on the bus must work at the same clock frequency, so slow devices can only insert wait cycles, and that at high speed the clock arrives at different places at different times (clock skew), so the bus must be short enough.

### 16.6.2. Asynchronous Buses

An asynchronous bus uses no common clock; it can accommodate devices of different speeds, there is no worry about clock skew, and the bus can be longer. It uses a handshake protocol.

**Definition 16.6.2 (Handshaking Protocol)** A protocol in which the two communicating parties use one or more pairs of request and acknowledge signals to notify each other of the completion of each step, and the other party proceeds to the next step accordingly, is called a **handshaking protocol**.

By the degree of dependence between the two signals, handshakes are of three kinds:

- Non-interlocked: the request and the acknowledge are both pulses of fixed width that are withdrawn automatically after a while without waiting for confirmation from the other side. Fast but unreliable.
- Half-interlocked: the master's request is withdrawn only after the slave's acknowledge, but the acknowledge signal withdraws itself after a while without waiting for confirmation from the master.
- Fully interlocked: the request is withdrawn only after the acknowledge, and the acknowledge is withdrawn only after the request has been withdrawn, so every signal change is triggered by a change in the other party's signal. This is the most reliable and suits devices of any speed; the price is that each transfer needs four signal changes (four-phase handshake) and is slower.

**Example 16.6.1 (Fully Interlocked Handshake of an Asynchronous Read)** An I/O device (the master) reads one word from main memory (the slave). There are three control lines: ReadReq (read request), DataRdy (data ready), and Ack (acknowledge), and the address and data time-share one set of data lines. At the start the device has already put the address on the data lines and asserted ReadReq:

1. Main memory sees ReadReq asserted, reads the address from the data lines, and asserts Ack;
2. The device sees Ack asserted, deasserts ReadReq, and releases the data lines;
3. Main memory sees ReadReq deasserted and deasserts Ack;
4. After reading out the data, main memory puts the data on the data lines and asserts DataRdy;
5. The device sees DataRdy asserted, reads the data from the data lines, and asserts Ack;
6. Main memory sees Ack asserted, deasserts DataRdy, and releases the data lines;
7. The device sees DataRdy deasserted and deasserts Ack; the transfer ends.

Steps 1-3 transfer the address and steps 4-7 transfer the data, each a fully interlocked handshake (step 4 is initiated by main memory, as step 1 is by the device).

:::

The two sides of an asynchronous bus have no common clock, and the receiver samples the other side's signals in its own clock domain, so control signals must pass through a **synchronizer** before use; otherwise they may suffer **metastability**. This is exactly why an asynchronous bus protocol requires that a party act only after seeing the other party's signal change stably.

**Example 16.6.2 (Bandwidth of Synchronous versus Asynchronous Buses)** Main memory takes 200 ns to read a word. The synchronous bus has a clock cycle of 50 ns, one cycle to send the address and one to send the data; on the asynchronous bus each handshake step takes 40 ns. Compare the bandwidth of the two for reading a 4-byte word each time.

Synchronous bus: 50 ns to send the address, 200 ns for the memory read, 50 ns to send the data, 300 ns in all, so the bandwidth is $4\,\mathrm{B}/300\,\mathrm{ns} = 13.3\,\mathrm{MB/s}$.

Asynchronous bus: step 1 takes 40 ns. In steps 2, 3, and 4, main memory starts reading as soon as it has the address in step 1, and the handshakes of steps 2 and 3 overlap with the memory read, so steps 2-4 take $\max(3 \times 40, 200) = 200\,\mathrm{ns}$; steps 5, 6, and 7 take $3 \times 40 = 120\,\mathrm{ns}$. The total is $40 + 200 + 120 = 360\,\mathrm{ns}$, and the bandwidth is $4\,\mathrm{B}/360\,\mathrm{ns} = 11.1\,\mathrm{MB/s}$.

:::

With these parameters the synchronous bus is slightly faster. The value of an asynchronous bus lies in connecting devices of different speeds and at larger distances, whereas a synchronous bus requires all devices to keep up with one clock.

### 16.6.3. Semi-Synchronous and Other Schemes

A compromise between the two is the semi-synchronous bus: the common clock is kept and all signals are sampled at clock edges, but the slave may insert any number of wait cycles with a Wait (Ready) signal; the left half of the figure shows this scheme. It has both the simplicity of a synchronous bus and the ability to accommodate devices of different speeds. Almost all synchronous buses today are of this form: the IRDY#/TRDY# of PCI, the ACK of Wishbone, and the VALID/READY of AXI all complete their handshakes at clock edges. There is also the split (split-transaction) bus, which breaks a read into a request transaction and a response transaction and releases the bus in between; see Section 16.8.

## 16.7. Designing a Bus Protocol: From valid/ready to Wishbone

### 16.7.1. Starting from the Needs of Memory Access

Suppose we want to design a set of synchronous connection signals between a RISC-V processor and a memory. When executing `lw a0, 0(a1)`, the processor must tell the memory which address to read and the memory must send the data back; when executing `sw a0, 0(a1)`, the processor must tell the memory which address to write and what data to write. So at least the following are needed:

- Address addr: the access address given by the processor;
- Write data w_data: the data the processor wants to write;
- Write enable we: distinguishes reads from writes;
- Read data r_data: the data returned by the memory.

There are two further problems. First, the processor does not access memory in every cycle, and when there is no valid access the memory should not read or write, to avoid unnecessary internal activity and side effects (reading a device register may change the device state). So we add a signal valid from the processor to the memory to indicate that the current request is valid. Second, the memory is much slower than the processor: if one access takes 50 ns and the processor clock cycle is 0.5 ns, one access spans about 100 cycles, and the time of different accesses is not always the same (whether the **row buffer** is hit, whether a refresh is in progress, [4.10.11](/4.10.11)). So we add a signal ready from the memory to the processor to indicate that the current operation can complete; for a read, the read data is valid at the clock edge at which the operation completes.

### 16.7.2. The valid/ready Handshake

Putting the signals above under a common clock gives a synchronous handshake protocol. Signal names carry a suffix from the processor's (master's) point of view: `_o` is an output of the processor and `_i` is an input of the processor.

| Signal | Direction | Meaning |
|---|---|---|
| clock_i | Input | Clock; all signals are sampled at the rising edge |
| valid_o | Processor → memory | The current request is valid |
| ready_i | Memory → processor | The current request can complete |
| addr_o | Processor → memory | Access address |
| we_o | Processor → memory | 1 for write, 0 for read |
| data_o | Processor → memory | Write data |
| be_o | Processor → memory | Byte enable: which bytes of a word take part in the read or write (`sb` and `sh` write only some bytes) |
| data_i | Memory → processor | Read data |

Protocol rules:

1. A request completes at a rising clock edge at which valid_o and ready_i are both 1.
2. Once the processor has issued a request (valid_o = 1), it cannot withdraw it before it completes, nor change addr_o, we_o, data_o, or be_o.
3. The read data data_i is valid only at the clock edge at which the request completes, and the processor samples it only then.

**Example 16.7.1** Below is a stretch of continuous bus activity; each column is a clock cycle, and completion is decided at the rising edge at the end of the cycle:

| Cycle | a | b | c | d | e | f | g | h |
|---|---|---|---|---|---|---|---|---|
| valid_o | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 1 |
| ready_i | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 1 |
| addr_o | 0x01 | - | 0x02 | 0x02 | - | 0x03 | 0x01 | 0x02 |
| we_o | 1 | - | 0 | 0 | - | 1 | 0 | 1 |
| data_o | 0x12 | - | - | - | - | 0x56 | - | 0x9a |
| data_i | - | - | - | 0x34 | - | - | 0x12 | - |
| Result | Write 0x12 to 0x01 | Idle | Wait | Read 0x02, get 0x34 | Idle | Write 0x56 to 0x03 | Read 0x01, get 0x12 | Write 0x9a to 0x02 |

In cycle c the processor issues a read request and the memory is not yet ready (ready_i = 0), so the processor keeps the request unchanged; in cycle d the memory is ready and the request completes at the end of d, so this read spans cycles c and d. In f, g, and h one request completes in each of three consecutive cycles: valid_o stays 1 and the address and data change every cycle. The 0x12 read back in g is exactly the value written in a.

:::

### 16.7.3. The Wishbone Bus

Real systems use standardized bus protocols, such as USB and PCIe (board level) and AXI and Wishbone (on chip).

**Definition 16.7.1 (Wishbone Bus)** The open on-chip bus standard published by the OpenCores community is called the **Wishbone bus**. Its master interface carries out a synchronous handshake with three signals, CYC (bus cycle), STB (strobe), and ACK (acknowledge), and a transfer completes at the rising clock edge at which $\mathrm{CYC} \land \mathrm{STB} \land \mathrm{ACK}$ is true.

The main Wishbone signals correspond one-to-one to the interface we designed above (the suffixes `_O` and `_I` are likewise from the master's point of view):

| Wishbone signal | Meaning | Corresponding signal of our design |
|---|---|---|
| CLK_I | Clock input | clock_i |
| CYC_O | Bus cycle valid: the master is using the bus (it may contain several transfers and is also used to request and hold the bus at the arbiter) | No separate counterpart |
| STB_O | Strobe: the master wants to send a request | valid_o |
| ACK_I | The slave completes the request | ready_i |
| ADR_O | Read/write address | addr_o |
| WE_O | Read or write | we_o |
| DAT_O | Write data | data_o |
| SEL_O | Byte enable | be_o |
| DAT_I | Read data | data_i |

There are also the reset RST_I, the optional error acknowledge ERR_I and retry RTY_I, and the STALL_I of pipelined mode. The specification requires of the master:

- It must not interrupt a request in progress: if in the previous cycle CYC_O = 1, STB_O = 1, and ACK_I = 0, then in this cycle it must keep CYC_O = 1 and STB_O = 1;
- It must not modify a request in progress: ADR_O, WE_O, DAT_O, and SEL_O must also remain unchanged;
- For a read request it samples DAT_I only at the rising edge where CYC_O, STB_O, and ACK_I are all 1; at other times the value of DAT_I must not affect the master's behavior.

The requirement of the slave is that the ADR_I, WE_I, DAT_I, and SEL_I provided by the master on the bus are valid only when CYC_I = 1 and STB_I = 1, and at other times their values must not affect the slave's behavior.

It is also recommended that the master pull CYC_O and STB_O low for one cycle after every request to separate adjacent requests; the slave is then simpler to implement, since it only has to acknowledge once whenever it sees a new request.

![A single read or write in Wishbone classic mode. After every request completes, the master pulls CYC_O and STB_O low for one cycle: a writes 0x12 to address 0x01; c and d read address 0x02, where the slave does not acknowledge in c, inserting one wait cycle, and acknowledges in d giving 0x34; f writes 0x56 to 0x03; h reads 0x01 and gets 0x12; j writes 0x9a to 0x02. Dashed lines are the completing edges where CYC, STB, and ACK are all active; slashes mean the signal is don't-care.](./plots/wishbone-timing.py)

The simplest slave is a set of readable and writable registers: it gives ACK in the cycle after it sees CYC and STB asserted. Since the master drops STB after completion, the ACK generated by the slave is exactly a one-cycle-wide pulse.

```systemverilog
module wb_regs (
  input  logic        clk_i, rst_i,
  input  logic        cyc_i, stb_i, we_i,
  input  logic [3:0]  adr_i,          // word address of 16 registers
  input  logic [31:0] dat_i,
  input  logic [3:0]  sel_i,
  output logic [31:0] dat_o,
  output logic        ack_o
);
  logic [31:0] regs [16];

  always_ff @(posedge clk_i) begin
    if (rst_i) begin
      ack_o <= 1'b0;
    end else begin
      // acknowledge one cycle after a new request; the master then drops STB
      ack_o <= cyc_i & stb_i & ~ack_o;
      if (cyc_i & stb_i & ~ack_o) begin
        if (we_i) begin
          for (int b = 0; b < 4; b++)
            if (sel_i[b]) regs[adr_i][8*b +: 8] <= dat_i[8*b +: 8];
        end else begin
          dat_o <= regs[adr_i];
        end
      end
    end
  end
endmodule
```

### 16.7.4. Several Slaves: Address Decoding and Multiplexing

A system usually has several slaves (a memory controller, a serial port, a timer, ...), each occupying a segment of the **address space**. The interconnect between a master and several slaves needs two pieces of logic:

- An address **decoder**: judges from the high bits of ADR which slave is being accessed and sends STB only to the selected one;
- A **multiplexer**: sends the DAT and ACK of the selected slave back to the master.

```mermaid
flowchart LR
  M["Master (CPU)"] -- "CYC, STB, ADR, WE, DAT_O, SEL" --> DEC["Address decoder"]
  DEC -- "STB (when selected)" --> S1["Slave 0: SRAM controller"]
  DEC -- "STB (when selected)" --> S2["Slave 1: UART controller"]
  S1 -- "DAT, ACK" --> MUX["Multiplexer"]
  S2 -- "DAT, ACK" --> MUX
  MUX -- "DAT_I, ACK_I" --> M
```

```systemverilog
// SRAM at 0x8000_0000-0x807F_FFFF, UART at 0x1000_0000-0x1000_FFFF
logic sel_sram, sel_uart;
assign sel_sram  = (wbm_adr[31:23] == 9'h100);
assign sel_uart  = (wbm_adr[31:16] == 16'h1000);

assign sram_stb  = wbm_cyc & wbm_stb & sel_sram;
assign uart_stb  = wbm_cyc & wbm_stb & sel_uart;

assign wbm_ack   = (sel_sram & sram_ack) | (sel_uart & uart_ack);
assign wbm_dat_i = sel_sram ? sram_dat : (sel_uart ? uart_dat : 32'h0);
```

Here ADR, WE, DAT_O, and SEL can be broadcast directly to all slaves, because slaves that are not selected do not see STB and, by the specification, ignore them. If there are several masters (for example the instruction-fetch and data-access interfaces of a CPU, or a CPU and a DMA engine), an arbiter must also be added on the master side (Section 16.5), with CYC serving as the bus request. A structure in which all masters share one path is called a shared bus; a structure that provides an independent path for each master-slave pair and lets different masters access different slaves at the same time is called a crossbar. The connection of a complete system on chip is in [4.10.19](/4.10.19).

### 16.7.5. Comparison with AXI

ARM's AMBA AXI is the most widely used on-chip bus. It splits a read or write into five independent channels, each using the same VALID/READY handshake:

| Channel | Direction | Content transferred |
|---|---|---|
| AW (write address) | Master → slave | Write address, burst length, transaction ID |
| W (write data) | Master → slave | Write data, byte strobe WSTRB, last-beat flag WLAST |
| B (write response) | Slave → master | Write completion and whether an error occurred |
| AR (read address) | Master → slave | Read address, burst length, transaction ID |
| R (read data) | Slave → master | Read data, error information, RLAST |

The rules of each channel are the same as in Section 16.7.2: a transfer completes at the rising clock edge at which VALID and READY are both 1; once the sender asserts VALID it cannot withdraw it or change the content before the transfer completes; and the sender must not wait for READY before asserting VALID (otherwise the two sides may wait for each other in a **deadlock**), whereas the receiver may wait for VALID before asserting READY.

Compared with Wishbone classic mode, the channels of AXI are decoupled: addresses and data are sent separately, reads and writes can proceed at the same time, a master can issue several addresses in a row without waiting for earlier data to return (multiple outstanding transactions, distinguished by ID, and responses with different IDs may return out of order), and one address can carry a series of data (a burst). These are exactly the split transactions and burst transfers of the next section. Correspondingly, AXI has many interface signals and is complex to implement; AMBA also includes APB for simple peripherals and the earlier AHB. TileLink, commonly used in the RISC-V ecosystem, is also a similar multi-channel protocol and has cache coherence built in.

## 16.8. Improving Bus Performance

### 16.8.1. Widening and Separation

- Increasing the width of the data lines: more data is transferred per cycle, at the cost of more pins and wires and higher cost.
- Separate address and data lines: the address and the data can be transferred at the same time (for example the next address and the current data), again at the cost of more lines; multiplexing saves lines, but every transaction must send the address first and then the data.

### 16.8.2. Burst Transfer

**Definition 16.8.1 (Burst Transfer)** A transfer method in which a bus transaction sends only a starting address at the beginning and then transfers several data items at adjacent addresses in succession, releasing the bus only when all of them have been transferred, is called a **burst transfer**, also called block transfer.

Burst transfer saves the overhead of addressing each data item separately and is especially suited to reading in and writing back cache blocks and to block transfers by DMA. The cost is more complex control, and a long burst lengthens the time other masters wait for the bus.

**Example 16.8.1** A synchronous bus has a clock of $100\,\mathrm{MHz}$ (period $10\,\mathrm{ns}$), with 32-bit address and data multiplexed. The memory delivers the first word in the 6th cycle after receiving the address and one word per cycle thereafter; after every transaction there is one idle bus cycle (to turn around the driving direction). Read a 64-byte cache block (16 words):

- Word by word: one transaction per word, address 1 cycle + wait 6 cycles + data 1 cycle + idle 1 cycle = 9 cycles, so 16 words take 144 cycles $= 1440\,\mathrm{ns}$, and the bandwidth is $64\,\mathrm{B}/1440\,\mathrm{ns} = 44.4\,\mathrm{MB/s}$.
- Burst: address 1 cycle + wait 6 cycles + data 16 cycles + idle 1 cycle = 24 cycles $= 240\,\mathrm{ns}$, and the bandwidth is $64\,\mathrm{B}/240\,\mathrm{ns} = 267\,\mathrm{MB/s}$.

Burst transfer raises the bandwidth by a factor of 6; for sufficiently large blocks the bandwidth approaches the bus peak of $4\,\mathrm{B}/10\,\mathrm{ns} = 400\,\mathrm{MB/s}$.

:::

The DDR memory interface is an extreme example of burst transfer: every DDR5 read or write transfers a fixed 16 beats (BL16), see [4.10.11](/4.10.11).

### 16.8.3. Split Transactions

**Definition 16.8.2 (Split Transaction)** A scheme that divides a read into two independent bus transactions, in which the master releases the bus immediately after issuing the request (command and address), and the slave requests the bus again when the data is ready and returns the data together with an identifier to the master, so that the bus can be used by other devices in between, is called a **split transaction**, and a bus that uses it is called a split-transaction bus.

Split transactions keep a slow slave from occupying the bus for a long time while it waits, so bus utilization and total throughput rise markedly, and several requests can be in flight at the same time. The costs are that every request must carry an identifier so that returned data can be matched with its request, that the slave must also be able to become a bus master (or the interconnect must return the data on its behalf), and that the latency of a single request usually increases slightly. Modern processor-memory interconnects, AXI, and PCIe are all split-transaction.

### 16.8.4. Multiple Masters

When several masters are allowed, the overhead of arbitration can also be reduced:

- Overlapped arbitration: arbitrate for the next transaction while the current transaction is in progress;
- Bus parking: when no other master requests, let the previous master keep the grant so that it can start its next transfer without arbitration;
- Overlapping address and data transfer: transfer the address of the next transaction while the previous transaction transfers its data (pipelining).

Modern memory buses use all of the techniques above.

## 16.9. PCI

### 16.9.1. Overview

PCI (Peripheral Component Interconnect) is a parallel shared-bus standard proposed by Intel in 1992 and maintained by the PCI-SIG; it was the standard I/O bus of PCs and servers from the 1990s to the 2000s and has now been completely replaced by PCIe, but PCIe retains its software model. It is the typical synchronous parallel shared bus:

- The clock is $33\,\mathrm{MHz}$ or $66\,\mathrm{MHz}$, and all signals are sampled at the rising clock edge;
- 32-bit address and data are multiplexed on one set of lines AD (64-bit extension AD[63:0]); the peak bandwidth is $133\,\mathrm{MB/s}$ for 32 bits at $33\,\mathrm{MHz}$ and $533\,\mathrm{MB/s}$ for 64 bits at $66\,\mathrm{MHz}$;
- Centralized independent-request arbitration (one REQ#, GNT# pair per device), with arbitration overlapped with the previous transaction (hidden arbitration);
- All transactions can be burst without a length limit, and the data width is selected by the byte enables;
- Plug and play: every device has a configuration space, and at system start-up software reads the device's vendor and type, assigns address ranges (base address registers, BARs) and interrupts.

### 16.9.2. Signals

A `#` after a PCI signal name marks it as active low.

| Signal | Function |
|---|---|
| CLK, RST# | Clock, reset |
| AD[31:0] | Multiplexed address and data |
| C/BE#[3:0] | Carries the bus command in the address phase (memory read, memory write, memory read multiple, I/O read/write, configuration read/write, ...) and the byte enables in the data phase |
| PAR | Even parity of AD and C/BE# |
| FRAME# | Driven by the master; asserted means a transaction has started and is in progress; deasserted before the last data phase |
| IRDY# | Initiator ready |
| TRDY# | Target ready |
| DEVSEL# | The slave has recognized that it is selected |
| STOP# | The slave asks to terminate the current transaction (disconnect or retry) |
| IDSEL | Chip select during configuration accesses |
| REQ#, GNT# | Bus request and grant, one pair per device |
| INTA#-INTD# | Level-triggered interrupt requests, which can be shared |
| PERR#, SERR# | Parity error and system error reports |

### 16.9.3. Read Transaction

A read transaction proceeds as follows (cycle $k$ means the $k$-th clock cycle, and signals are sampled at the rising edge at the end of a cycle):

| Cycle | FRAME# | AD | C/BE# | IRDY# | TRDY# | DEVSEL# | Description |
|---|---|---|---|---|---|---|---|
| 1 | Asserted | Address | Read command | Deasserted | Deasserted | Deasserted | Address phase: the master that has been granted sends the address and command |
| 2 | Asserted | Turnaround | Byte enables | Asserted | Deasserted | Asserted | The master releases AD; the slave decodes the address and asserts DEVSEL# |
| 3 | Asserted | Data 1 | Byte enables | Asserted | Asserted | Asserted | IRDY# and TRDY# are both asserted; data 1 is transferred at the end of the cycle |
| 4 | Asserted | - | Byte enables | Asserted | Deasserted | Asserted | The slave is not ready; a wait cycle is inserted |
| 5 | Asserted | Data 2 | Byte enables | Asserted | Asserted | Asserted | Data 2 is transferred |
| 6 | Deasserted | Data 3 | Byte enables | Asserted | Asserted | Asserted | The master deasserts FRAME#, indicating the last data phase; data 3 is transferred |
| 7 | Deasserted | Turnaround | - | Deasserted | Deasserted | Deasserted | Both sides deassert IRDY#, TRDY#, and DEVSEL#; the bus returns to idle |

1. After being granted, the master asserts FRAME# to start the read transaction and sends the address to read on AD and the read command on C/BE#.
2. Each slave recognizes from AD whether it is selected. The master releases control of AD (in a read transaction AD must be driven by the slave instead, which needs a turnaround cycle), gives on C/BE# which bytes of AD are valid (1-4 bytes), and asserts IRDY# to show that it is ready to receive data.
3. The selected slave asserts DEVSEL# to show that it has received the command and will respond; it puts the data read out on AD and asserts TRDY# to tell the master to receive it. The master reads the first data at the rising edge at the end of cycle 3 (the 4th clock edge) and may change C/BE# as needed.
4. If the slave is not fast, it deasserts TRDY# to insert wait cycles; the master can also deassert IRDY# to insert waits.
5. When the master wants to end the transfer, it deasserts FRAME# in the last data phase and deasserts IRDY# after the transfer; the slave deasserts TRDY# and DEVSEL# accordingly, and the bus returns to idle.

A write transaction is similar to a read, but after the address phase the master drives the write data on AD directly and no turnaround cycle is needed. PCI has several further optimizations: arbitration in parallel with data transfer; a master keeps the grant when there are no other requests (bus parking); a slave can use STOP# to disconnect or ask for a retry, and the master with FRAME# or the arbiter with GNT# can end an overly long occupation; for slow devices, delayed transactions are used (the slave records the request and makes the master retry, releasing the bus in the meantime), which is already close to a split transaction. PCI 2.2 also introduced MSI: an interrupt is signaled by a memory write instead of an interrupt line ([4.10.17](/4.10.17)).

## 16.10. From Parallel Shared Buses to Serial Point-to-Point Links

### 16.10.1. Limits of the Parallel Shared Bus

The frequency of PCI stopped at $66\,\mathrm{MHz}$ (PCI-X, used in servers, raised it to $133\,\mathrm{MHz}$, and version 2.0 reached $533\,\mathrm{MT/s}$ by transferring data two and four times per clock), because the faster a parallel shared bus runs, the more problems it has: the dozens of parallel signal lines have different trace lengths and loads, and the difference in arrival times (skew) exceeds a clock cycle at high frequencies; the clock itself also has skew; the more devices attached, the larger the load capacitance and the worse the reflections; **crosstalk** between adjacent lines grows with frequency; and one slow device drags down the whole bus.

The remedy is to switch to serial, point-to-point, differential links: each link connects only two devices, with no sharing and no arbitration, so load and impedance can be matched precisely; transmission over differential pairs resists interference; the clock is embedded in the data stream and is extracted from signal transitions by a clock-and-data-recovery circuit at the receiver, so there is no skew between several wires; and when more bandwidth is needed, several independent serial lanes are used in parallel, with the skew between lanes removed by buffering at the receiver. A single signal line can then work at an equivalent frequency of tens of GHz. "Logically a bus, physically a switch": software still sees a bus-style address space and transactions, while physically it is a point-to-point network connected by switches. SATA, USB, PCIe, and Ethernet all took this road.

### 16.10.2. PCIe

**Definition 16.10.1 (PCI Express)** The serial point-to-point I/O interconnect standard published by the PCI-SIG from 2003 to replace PCI is called **PCI Express**, abbreviated PCIe. It is software-compatible with the configuration space and transaction model of PCI; physically, a link made of one or more serial lanes connects two devices, and devices form a tree topology through switches.

- Lanes and links: a lane consists of two differential pairs, one for transmitting and one for receiving, and can transfer in both directions at the same time (full duplex). A link consists of 1, 2, 4, 8, or 16 lanes, written ×1, ×4, ×16, and so on, with data distributed byte by byte over the lanes in turn. Graphics cards usually use ×16 and NVMe **solid-state drives** use ×4.
- Topology: on the processor side is the root complex, devices are called endpoints, and switches can be placed between to expand the ports. During software enumeration the whole tree is seen as a hierarchy of PCI buses, so the PCI driver model can be reused.
- Layers:
  - Transaction layer: generates and parses transaction layer packets (TLPs): memory reads and writes, I/O and configuration reads and writes, and messages (including interrupts). Read requests are non-posted, and the slave returns the data in a separate tagged completion packet, so PCIe is split-transaction; write requests are posted and need no acknowledgment. The transaction layer also uses credit-based flow control: the receiver tells the sender in advance how much buffer space it has left, and the sender transmits only when it has credit, so packets are never lost because the receiver's buffer is full.
  - Data link layer: adds a sequence number and a 32-bit **cyclic redundancy check** (LCRC) to every TLP; the receiver checks and returns an ACK or NAK, and the sender retransmits on error, which makes the link reliable.
  - Physical layer: encoding, scrambling, serialization, and differential driving, and link training (negotiating speed and lane count).

Each PCIe generation doubles the speed of a single lane and improves the encoding to reduce overhead:

| Version | Specification released | Per-lane rate | Encoding | ×1 one-way bandwidth | ×16 one-way bandwidth |
|---|---|---|---|---|---|
| 1.0 | 2003 | $2.5\,\mathrm{GT/s}$ | 8b/10b | $250\,\mathrm{MB/s}$ | $4\,\mathrm{GB/s}$ |
| 2.0 | 2007 | $5\,\mathrm{GT/s}$ | 8b/10b | $500\,\mathrm{MB/s}$ | $8\,\mathrm{GB/s}$ |
| 3.0 | 2010 | $8\,\mathrm{GT/s}$ | 128b/130b | $0.985\,\mathrm{GB/s}$ | $15.8\,\mathrm{GB/s}$ |
| 4.0 | 2017 | $16\,\mathrm{GT/s}$ | 128b/130b | $1.97\,\mathrm{GB/s}$ | $31.5\,\mathrm{GB/s}$ |
| 5.0 | 2019 | $32\,\mathrm{GT/s}$ | 128b/130b | $3.94\,\mathrm{GB/s}$ | $63\,\mathrm{GB/s}$ |
| 6.0 | 2022 | $64\,\mathrm{GT/s}$ | PAM4, FLIT | about $7.5\,\mathrm{GB/s}$ | about $120\,\mathrm{GB/s}$ |
| 7.0 | 2025 | $128\,\mathrm{GT/s}$ | PAM4, FLIT | about $15\,\mathrm{GB/s}$ | about $240\,\mathrm{GB/s}$ |

GT/s is billions of transfers per second; in 1.0 through 5.0 each transfer is one bit. The 8b/10b code turns every 8 data bits into 10 bits, which guarantees enough transitions to recover the clock and keeps the DC balance, at an overhead of 20%: $2.5\,\mathrm{GT/s} \times 8/10 = 2\,\mathrm{Gb/s} = 250\,\mathrm{MB/s}$. Version 3.0 switched to the 128b/130b code (a 2-bit sync header per 128 bits, together with scrambling to guarantee transitions), lowering the overhead to about 1.5%: $8 \times 128/130 = 7.88\,\mathrm{Gb/s} \approx 0.985\,\mathrm{GB/s}$.

Version 6.0 no longer raises the symbol rate but switches to four-level pulse amplitude modulation (PAM4): each symbol has four levels and carries 2 bits, so $32\,\mathrm{G}$ symbols per second give $64\,\mathrm{GT/s}$. The spacing between the four levels is only one third of that of two levels and the bit error rate rises markedly, so 6.0 introduces a fixed-size flow control unit (FLIT, 256 bytes) with forward error correction (FEC) and a stronger CRC added inside it, and transmits and retransmits in units of FLITs; over 90% of a FLIT is transaction-layer payload, and the bandwidths of 6.0 and 7.0 in the table roughly account for the remaining overhead. Version 7.0 keeps PAM4 and FLIT and doubles the rate again.

**Example 16.10.1** An NVMe SSD uses PCIe 4.0 ×4; the one-way bandwidth of the interface is $4 \times 1.97 = 7.88\,\mathrm{GB/s}$, and after protocol overhead such as TLP headers the sequential read of the drive is typically around $7\,\mathrm{GB/s}$; with PCIe 5.0 ×4 the interface bandwidth is $15.75\,\mathrm{GB/s}$ and the sequential read can reach about $14\,\mathrm{GB/s}$ ([4.10.15](/4.10.15)). A graphics card on PCIe 5.0 ×16 has $63\,\mathrm{GB/s}$ in each direction to the host, still more than an order of magnitude below the bandwidth of the card's own video memory (measured in TB/s), which is why large-model training keeps its data in video memory as much as possible.

:::

### 16.10.3. CXL and UCIe

A PCIe device's accesses to main memory are not cache-coherent: if an accelerator wants to share data structures with the CPU, software has to flush caches or use uncacheable memory.

**Definition 16.10.2 (Compute Express Link)** The processor-to-device interconnect standard built on the PCIe physical layer that multiplexes three protocols, I/O, cache-coherent access, and memory access, over the same link is called **Compute Express Link**, abbreviated CXL.

The three CXL protocols are: CXL.io (which is PCIe, used for discovery, configuration, and ordinary I/O); CXL.cache (a device can coherently cache host memory, used for accelerators); and CXL.mem (the host can access memory on a device with ordinary load/store, used for memory expansion). CXL 1.1 and 2.0 are based on PCIe 5.0 and CXL 3.x on PCIe 6.0, and support switching and memory pooling and sharing among several hosts. Servers use CXL memory expansion cards to attach large amounts of memory in addition to the DDR channels, at the cost of a latency of the order of a hundred nanoseconds more than local DRAM.

When a processor is packaged from several chiplets, a standardized high-density interconnect is also needed between the chiplets: UCIe (Universal Chiplet Interconnect Express, released in 2022) specifies the physical and protocol layers of in-package chiplet-to-chiplet connections (which can carry PCIe and CXL), so that chiplets from different vendors and process technologies can be combined. In parallel there are vendor-proprietary interconnects, such as AMD's Infinity Fabric and NVIDIA's NVLink.

## 16.11. Choosing Bus Parameters

In designing or selecting a bus, every parameter must be traded off between performance and cost:

| Parameter | Higher performance | Lower cost |
|---|---|---|
| Address and data lines | Separate | Multiplexed |
| Data width | The wider the faster (such as 64 bits) | The narrower the cheaper (such as 8 bits) |
| Transfer unit | Multiword (burst) transfers reduce bus overhead | Single-word transfers are simpler |
| Masters | Several masters (arbitration needed) | A single master |
| Transactions | Split transactions | One transaction holds the bus until it ends |
| Timing | Synchronous | Asynchronous |
| Transfer mode | Short distance on board: parallel; high speed over long distance: serial point-to-point | Low speed: serial (few pins) |

The last row reflects the change in technology: formerly "parallel is faster than serial", so high-performance buses were made wide; today signal rates are limited by skew and crosstalk, and all high-speed board-level and off-chassis connections are serial differential links (PCIe, USB, SATA, Ethernet), while parallel survives only on chip (on-chip buses can be hundreds of bits wide) and in memory interfaces (DDR is still parallel, but each data line has its own training and delay calibration).

## Summary

- A bus (Definition 16.1.1) is a set of signal lines shared by several components together with its protocol: easy to extend and low in cost, but with shared bandwidth and a speed limited by length and load. The shared signal lines are driven with tri-state buffers or wired-AND.
- Structures developed from the single bus to dual and three buses layered by speed; the x86 platform evolved from the front-side bus with north and south bridges to an integrated memory controller, a PCIe root complex, and point-to-point processor interconnects.
- The signal lines fall into data, address, and control groups; a bus standard has four layers: mechanical, electrical, signal and timing, and transaction protocol.
- The master initiates transactions and the slave responds (Definitions 16.4.1 and 16.4.2); several masters need arbitration (Definition 16.5.1): the daisy chain needs few lines but is unfair and slow, counter-based polling is flexible, and independent requests are the fastest; distributed arbitration has self-selection (the bit-by-bit arbitration of CAN and I²C) and collision detection.
- Timing: a synchronous bus is simple and fast but requires a common clock (Definition 16.6.1); an asynchronous bus uses a handshake (Definition 16.6.2), with the fully interlocked handshake the most reliable (Example 16.6.1); semi-synchronous (Wait/Ready) is a compromise between the two and is the common form of today's synchronous handshake protocols.
- The valid/ready handshake follows from the needs of memory access: a request completes at the rising edge of valid ∧ ready, and a pending request cannot be withdrawn or modified (Example 16.7.1). Wishbone (Definition 16.7.1) completes on $\mathrm{CYC} \land \mathrm{STB} \land \mathrm{ACK}$; several slaves are connected with address decoding and multiplexing. AXI splits reads and writes into five VALID/READY channels and supports bursts and multiple outstanding transactions.
- Improving bus performance: widening, separating address and data, burst transfer (Definition 16.8.1, Example 16.8.1), split transactions (Definition 16.8.2), overlapped arbitration, and bus parking.
- PCI is the typical synchronous parallel shared bus (FRAME#, IRDY#, TRDY#, DEVSEL#) and is now history; PCIe (Definition 16.10.1) is a serial point-to-point, layered, split-transaction link whose rate doubles with each generation and which uses PAM4 and FLIT from 6.0; CXL (Definition 16.10.2) adds coherent caching and memory access on top of PCIe, and UCIe connects chiplets inside a package.

## Questions

1. In daisy-chain arbitration, why may the device farthest from the arbiter never obtain the bus? Give a way to improve fairness while keeping a single grant chain.

   **Answer** The grant signal BG starts at the arbiter and is passed on device by device, and it is intercepted by the first device in the chain that has a request. If devices near the front request frequently, BG never reaches the later ones, which "starve".

   One way is to let a device, after using the bus, issue no new request until all the requests on the BR line have been served once (a "fair" daisy chain, in which a device that has released the bus must observe one idle period on the bus before it may request again); another is to close the grant chain into a ring and start passing from the device after the one that last obtained the bus, giving round-robin priority, but this needs distributed chain control and a more complex structure.
2. In Example 16.6.2, if the time for main memory to read a word is cut from 200 ns to 40 ns, what are the bandwidths of the synchronous bus (clock cycle unchanged) and the asynchronous bus? Which is faster?

   **Answer** Synchronous bus: 50 ns for the address, the memory read still occupies at least one whole cycle of 50 ns, and 50 ns for the data, 150 ns in all, so the bandwidth is $4\,\mathrm{B}/150\,\mathrm{ns} = 26.7\,\mathrm{MB/s}$.

   Asynchronous bus: step 1 takes 40 ns; steps 2-4 take $\max(3 \times 40, 40) = 120\,\mathrm{ns}$; steps 5-7 take 120 ns; the total is 280 ns and the bandwidth is $4\,\mathrm{B}/280\,\mathrm{ns} = 14.3\,\mathrm{MB/s}$.

   The synchronous bus is faster. Once the memory is fast, the round-trip overhead of the asynchronous handshake itself becomes the main part, whereas the synchronous bus is affected only by the quantization to clock cycles.
3. In the valid/ready protocol, what goes wrong if the processor is allowed to withdraw or modify a request before ready arrives? Give an example.

   **Answer** The memory (or device) may already have started an operation with side effects based on the old request. For example, the processor issues "read the serial port data register" and then changes to another address before completion: the serial port may already have taken that byte out of its receive buffer (the read clears the buffer), and the byte is lost; or if a write request changes its data before completion, the memory may write a value that is half old data and half new. With the rule "once issued, it must not change before completion", the slave can sample the request in any cycle, which makes the implementation simplest.
4. A Wishbone slave takes 3 cycles after receiving a request before it gives ACK. Draw (or write in a table) the waveforms of CYC, STB, ACK, and ADR when the master reads two addresses A and B in succession (the master pulls CYC and STB low for one cycle after each completion). How many cycles do the two reads take in all?

   **Answer** Suppose the read of A is issued in cycle 1:

   | Cycle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
   |---|---|---|---|---|---|---|---|---|---|
   | CYC, STB | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | - |
   | ACK | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | - |
   | ADR | A | A | A | - | B | B | B | - | - |

   If "3 cycles" means that ACK is given in the 3rd cycle after the request is issued, each read takes 3 cycles, and with the 1 idle cycle in between the two reads take 7 cycles in all (the second read completes at the end of cycle 7). The master keeps ADR = A unchanged in cycles 1-3 and samples DAT_I only at the end of cycle 3.
5. Do PCIe 3.0 ×4 and PCIe 4.0 ×2 have the same bandwidth? Why do modern SSDs and graphics cards prefer a newer generation to more lanes?

   **Answer** Yes: $4 \times 0.985 = 2 \times 1.97 \approx 3.94\,\mathrm{GB/s}$ (one way). A newer generation reaches the same bandwidth with fewer lanes, saving the limited number of lanes, pins, and traces on the processor and motherboard; conversely, with the same lane count, upgrading the generation doubles the bandwidth. The price is that higher-rate signals place higher demands on motherboard traces, connectors, and retimers, and consume more power.
6. Compute the effective bandwidth in each direction of PCIe 2.0 ×8 and PCIe 3.0 ×8, and explain why the symbol rate of 3.0 rises only from 5 to 8 GT/s while the bandwidth almost doubles.

   **Answer** 2.0: $5 \times 8/10 = 4\,\mathrm{Gb/s}$ per lane, and ×8 gives $32\,\mathrm{Gb/s} = 4\,\mathrm{GB/s}$. 3.0: $8 \times 128/130 = 7.88\,\mathrm{Gb/s}$ per lane, and ×8 gives $63\,\mathrm{Gb/s} \approx 7.88\,\mathrm{GB/s}$.

   Version 3.0 replaces the 8b/10b code (20% overhead) with the 128b/130b code (about 1.5% overhead), and the effective bit rate rises from $0.8 \times 5 = 4$ to $0.985 \times 8 = 7.88\,\mathrm{Gb/s}$, almost doubling. The job of maintaining the transition density is taken over by scrambling.
7. (Open question) Why have parallel buses been replaced by serial links at the board level, while on-chip buses and DDR memory interfaces are still parallel?

   **Answer** The bottleneck of a board-level parallel bus is skew between the lines, load capacitance, reflections, and crosstalk, which become harder to control as the frequency rises; a serial differential link embeds the clock in the data, each pair recovers its clock independently, the skew problem disappears, a single pair can run at tens of Gb/s, and more lanes are added when more bandwidth is needed.

   On chip the wires are extremely short, the loads are known, and everything is driven by the same clock, so skew is easy to control and widening costs almost nothing (no extra pins are needed), while serialization and deserialization add latency and power, so on-chip buses stay wide and parallel. DDR demands very low latency, and the memory chips must be cheap and low in power, so complex serial transceivers do not pay off; it copes with skew by training the delay of each data line individually (read and write leveling) and pushes the rate to about $8\,\mathrm{Gb/s}$ per line in parallel form. There are, however, schemes that connect memory with serial links, such as CXL memory expansion (Section 16.10.3).
