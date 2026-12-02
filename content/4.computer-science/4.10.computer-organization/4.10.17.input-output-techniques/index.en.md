---
title: Input/Output Techniques
description: "The role of the I/O system and the problems it must solve, device classification and data rates; I/O ports and memory-mapped versus port-mapped addressing; programmed I/O (polling) and its cost; interrupt-driven I/O: requests, masking, priority resolution, response conditions and sequence, service routines, nesting and mask words, from the 8259A to the APIC, MSI, and the RISC-V PLIC, and the cost of interrupts; the components and transfer sequence of a DMA controller, the three ways DMA shares the bus (halting the CPU, cycle stealing, interleaving), DMA and cache coherence, descriptor rings and the IOMMU; I/O channels and peripheral processors; a comparison of the techniques and I/O system design."
source_hash: 3e025cf2281a
---

A processor and a memory are useful only if they exchange information with the outside world: programs and data must be read in from the keyboard, disk, and network, and results must be sent out to the screen, printer, disk, or network. Input/output (I/O) devices are of many kinds, differ in function, differ in speed by more than ten orders of magnitude, and work asynchronously with the processor; how to let the processor control them without being slowed down by them is the central problem of the I/O system. This chapter discusses five ways in which the processor controls I/O: programmed I/O (polling), interrupts, direct memory access (DMA), I/O channels, and peripheral processors. Each in turn shifts more of the transfer work from the processor to dedicated hardware. The general concept of interrupts and the RISC-V **trap** mechanism were discussed in [4.10.10](/4.10.10); here we concentrate on the device interface, priority resolution, and nesting of I/O interrupts. DMA uses the **bus master** and **bus arbitration** of the previous chapter ([4.10.16](/4.10.16)); the **device drivers**, interrupt handling, and DMA programming on the **operating system** side are in [4.11.8](/4.11.8); device interfaces and concrete peripherals are in [4.10.18](/4.10.18).

## 17.1. The Role of the I/O System and Its Problems

### 17.1.1. I/O Devices

The I/O system is the channel through which a computer exchanges information with the outside world. It began with punched cards and paper tape, then keyboards, displays, printers, and mice, and today also multimedia data such as images and speech, computer networks, and all kinds of sensors and human-interface devices. Devices can be classified by three characteristics: behavior (input, output, or storage), partner (human or machine), and data rate.

| Device | Behavior | Partner | Data rate (order of magnitude) |
|---|---|---|---|
| Keyboard | Input | Human | $10\,\mathrm{B/s}$ |
| Mouse | Input | Human | $10^2$-$10^3\,\mathrm{B/s}$ |
| Microphone, speaker (audio) | Input, output | Human | $10^5\,\mathrm{B/s}$ |
| Laser printer | Output | Human | $10^6\,\mathrm{B/s}$ |
| Display (4K, 60 Hz, 24-bit color) | Output | Human | $1.5\,\mathrm{GB/s}$ |
| Hard disk | Storage | Machine | $2.5 \times 10^8\,\mathrm{B/s}$ |
| NVMe **solid-state drive** | Storage | Machine | $10^{10}\,\mathrm{B/s}$ |
| Ethernet adapter (1-400 Gb/s) | Input, output | Machine | $10^8$-$5 \times 10^{10}\,\mathrm{B/s}$ |

The character of I/O devices can be summed up as "many, miscellaneous, and unequal": many kinds, varied functions, and different speeds, from a dozen or so bytes per second for a keyboard to tens of GB per second for a network adapter, a range of more than nine orders of magnitude.

### 17.1.2. Problems to Be Solved

The I/O system has to solve three kinds of problems:

- Control method: how the CPU controls input and output, how it learns that a device is ready or has finished, and who moves the data. These are the I/O techniques of this chapter.
- Transfer method: along what path and in what manner and at what rate data is transferred. This is the question of the **bus** ([4.10.16](/4.10.16)) and of interfaces ([4.10.18](/4.10.18)).
- Data recognition and conversion: converting analog signals, speech, images, and so on into characters or data the computer can recognize, or the reverse. This is done by the device itself.

As for the control method, what has to be dealt with is the speed difference between CPU and device (a CPU executes several instructions per nanosecond, while a mechanical device needs several milliseconds to finish one operation), the asynchrony in time (when a device is ready has nothing to do with the program the CPU is executing), and coordination when several devices request service at once. By the degree of processor involvement, the I/O techniques are:

| Technique | Basic idea |
|---|---|
| Programmed I/O | The CPU queries device status with I/O instructions and controls the peripheral directly |
| Interrupts | The device raises a request when ready, and the CPU turns to handle it after responding; otherwise CPU and device work in parallel |
| Direct memory access | A dedicated DMA controller transfers blocks of data between the device and **main memory**, and the CPU takes part only at the start and the end |
| I/O channel | A dedicated I/O processing unit that can execute channel programs manages several devices |
| Peripheral processor | An independent general-purpose processor does all the I/O work |

## 17.2. I/O Ports and Addressing

A device is attached to the system through an interface (I/O controller). The interface contains several registers that the CPU can access, called I/O ports, usually of three kinds:

- Data register (data port): temporarily holds the data exchanged between CPU and device;
- Status register (status port): reflects the state of the device, such as ready, busy, or error;
- Control register (command port): the CPU writes commands into it, such as start, stop, set the operating mode, or enable interrupts.

For the CPU to access these ports, they must be given addresses.

**Definition 17.2.1 (Port-Mapped I/O)** An addressing scheme that sets up for the I/O ports an independent address space separate from the main-memory address space and accesses the ports with dedicated input/output instructions is called **port-mapped I/O**, also called isolated I/O.

The other scheme addresses the I/O ports and memory locations uniformly: the ports occupy part of the main-memory **address space** and are accessed with ordinary load/store instructions; this is **memory-mapped I/O**.

| | Unified addressing (memory-mapped I/O) | Separate addressing |
|---|---|---|
| Access instructions | Ordinary load/store, with all **addressing modes** and arithmetic instructions available | Dedicated I/O instructions (`in`, `out` on x86) with limited addressing modes |
| Address space | Occupies part of the memory address space | A separate I/O space (64 K 8-bit ports on x86) that does not use memory addresses |
| Decoding | Address decoding must distinguish memory from devices | Distinguished by the instruction itself (I/O read/write commands on the bus); port addresses are short and decoding is simple |
| Protection | Controlled by the **permission bits** of the **page table**; a device can be mapped to a given process page by page | Controlled by **privilege levels** and the I/O permission bitmap |
| Used by | RISC-V, ARM, and almost all RISC machines, and PCIe devices on x86 | Legacy devices of x86 (kept for compatibility) |

RISC-V has only memory-mapped I/O ([4.10.2](/4.10.2)). For example, on the `virt` platform of QEMU and in the lab system of this course, the registers of the serial port controller start at address `0x1000_0000` (for the register layout see [4.10.18](/4.10.18)), and when a program reads and writes these addresses with `lb`/`sb` it is exchanging data and status with the serial port.

Two points need attention in memory-mapped I/O. First, device registers must not be cached: reading a status register must actually access the device every time, and a command write must reach the device immediately. In hardware this is distinguished by an attribute of the address space (the physical memory attributes of RISC-V mark I/O regions as non-cacheable, and x86 has the memory type UC); in software one must prevent the compiler from merging or deleting repeated reads, and in C a pointer to a device register is qualified with `volatile`. Second, the order of accesses matters: first write the data register and then write the "start" command, and the two writes must not be reordered by the processor or the interconnect; insert a `fence` when necessary (the RISC-V `fence` instruction can separately constrain the order of I/O accesses).

## 17.3. Programmed I/O

### 17.3.1. The Polling Procedure

In programmed I/O (program-controlled query), the transfer of data between CPU and device is done entirely by the CPU executing a program; this is **programmed I/O**. How does the CPU know when the device is ready? It reads the status register of the device repeatedly until the device reports ready; this is **polling**. Take outputting a string of characters as an example:

```mermaid
flowchart TD
  A["Fetch next character"] --> B["Read status register"]
  B --> C{"Device ready?"}
  C -- "No" --> B
  C -- "Yes" --> D["Write character to data register"]
  D --> E{"All output done?"}
  E -- "No" --> A
  E -- "Yes" --> F["End"]
```

On the device side: the device takes the character from the data register, and after processing it sets the status register to "ready" and waits for the next character. In RISC-V assembly the loop looks roughly as follows (bit 5 of `STATUS` being 1 means the next character can be accepted, as in the line status register of the 16550 serial port):

```asm
# a0 = address of a NUL-terminated string, t0 = device base address
putstr:
    lbu   t1, 0(a0)          # next character
    beqz  t1, done
wait:
    lbu   t2, 5(t0)          # read the status register
    andi  t2, t2, 0x20       # transmitter ready?
    beqz  t2, wait           # busy-wait until ready
    sb    t1, 0(t0)          # write the character to the data register
    addi  a0, a0, 1
    j     putstr
done:
    ret
```

For simple devices that are always ready (switches, indicator lights), the query can be omitted and the data port read or written directly, which is called unconditional transfer.

### 17.3.2. Cost

Programmed I/O has the lowest hardware cost, but the CPU idles while waiting for the device and works serially with it, which is inefficient and takes up CPU resources heavily. How often one must poll depends on the device: polling must be frequent enough not to lose data.

**Example 17.3.1** A processor has a clock rate of $2\,\mathrm{GHz}$, and one poll (calling the polling routine, reading the status register, returning) takes 400 clock cycles. Compute the fraction of CPU time taken by polling in each of the following three cases:

1. A mouse needs to be polled 60 times per second to avoid losing movement;
2. A device transfers data at $2\,\mathrm{MB/s}$, 4 bytes per poll, and no data may be lost;
3. A device transfers data at $1\,\mathrm{GB/s}$, 4 bytes per poll.

(1) There are $60 \times 400 = 24\,000$ cycles per second, which is $24\,000 / (2 \times 10^9) = 0.0012\%$, negligible.

(2) $2 \times 10^6 / 4 = 5 \times 10^5$ polls per second are needed, a total of $5 \times 10^5 \times 400 = 2 \times 10^8$ cycles, which is 10%. This is already a considerable cost, and even when the device is idle, polling must continue at this frequency as long as data might arrive.

(3) $2.5 \times 10^8$ polls per second are needed, requiring $10^{11}$ cycles, 50 times the capacity of the processor, which is impossible.

:::

Programmed I/O is therefore suitable only for low-speed devices, or when the CPU has nothing else to do anyway (simple embedded systems, the monitor program of the boot stage). Interestingly, at the other extreme it becomes reasonable again: for NVMe SSDs and fast network adapters that perform millions of I/Os per second and need only a few microseconds each, the cost of one interrupt (saving context, polluting the cache) can exceed the wait itself, so high-performance systems dedicate a core to polling the completion queue (the polling mode of Linux `io_uring`, the network stack DPDK that runs in **user mode**); see [4.11.8](/4.11.8#sec-8.1.2).

## 17.4. Interrupt-Driven I/O

### 17.4.1. Basic Idea

**Definition 17.4.1 (Interrupt-Driven I/O)** An I/O technique in which the CPU continues to execute the original program after starting the device; when the device is ready or has finished the operation it sends an interrupt request to the CPU, which suspends the program being executed, turns to execute the corresponding service routine, and returns to the original program to continue after the handling is finished, so that the data transfer is driven by interrupts, is called **interrupt-driven I/O**, also called program interrupt I/O.

With an **interrupt**, the CPU and the peripheral work at the same time, the efficiency of the CPU is raised, and several peripherals can be managed at once. Its uses are not limited to I/O: handling of hardware faults, human-computer interaction, timed switching in multiprogramming and time-sharing systems, real-time monitoring, the link between application programs and the operating system (the trap of a **system call**), and communication among the processors of a multiprocessor all rely on the interrupt mechanism.

Interrupt sources fall into two kinds: external interrupts, which come from components outside the processor such as I/O devices and timers and have nothing to do with the instruction being executed; and internal interrupts (**exceptions**), which are caused by hardware faults or program errors inside the processor (illegal instruction, **page fault**) or by a trap instruction deliberately executed by the program (**trap**). The classification of exceptions and the RISC-V trap mechanism are in [4.10.10](/4.10.10). Below we discuss the external interrupts of I/O devices.

### 17.4.2. Interrupt Requests, Masking, and Priority Resolution

Each interrupt source has an interrupt request **flip-flop** that the device sets to 1 when it requests service, until the request is acknowledged or cleared. The request flip-flops of all sources together form the interrupt request register.

**Definition 17.4.2 (Interrupt Masking)** A mechanism, set by software, that selectively prevents the requests of certain interrupt sources from being acknowledged by the CPU is called **interrupt masking**. Each interrupt source has a mask flip-flop, and together they form a word called the mask word; a masked request stays in the request register but does not take part in priority resolution, and can be acknowledged only after the mask is lifted.

Besides the masks of individual sources, the CPU has an overall interrupt-enable flip-flop: with interrupts disabled (DI) no maskable interrupt is acknowledged, and only after interrupts are enabled (EI) are they. In RISC-V the global enable is the MIE bit of `mstatus`, the per-source enables are the bits of the `mie` register, and pending requests are reflected in `mip` ([4.10.10](/4.10.10)). A few urgent events (power failure, memory parity error) are non-maskable interrupts (NMI).

When several interrupt sources request at the same time, the priority decides which to acknowledge first; this is called interrupt priority resolution. In general hardware faults are highest, followed by high-speed devices and then low-speed devices. There are two implementations:

- Software polling: all interrupts share one entry point, and the service routine reads the status registers of the devices in priority order, the first one found being served first. The hardware is simple and changing the priority only requires changing the polling order, but polling takes time and the response is slow.
- Hardware priority resolution: a queuing circuit selects the unmasked request of highest priority. It can use a chain structure (the interrupt acknowledge signal passes through the devices in turn, the same as the daisy-chain arbitration of Section 16.5.2) or independent requests with a **priority encoder**. Hardware resolution usually also supplies the number of the interrupt source (interrupt type number or vector number), from which the CPU looks up the **exception table** (**interrupt vector table**) directly to find the entry address of the service routine; this is the **vectored interrupt**, which needs no further polling.

### 17.4.3. Interrupt Response and Handling

The conditions for the CPU to respond to an interrupt are: there is an unmasked interrupt request; the CPU is in the interrupt-enabled state; the current instruction has finished (interrupts are acknowledged only at instruction boundaries; for how the insertion point is chosen in an **instruction pipeline** see [4.10.10](/4.10.10)); and no interrupt of higher priority is being handled (or this has been decided by the **interrupt mask**, see Section 17.4.4).

A complete interrupt has three phases: request, response, and handling:

```mermaid
flowchart TD
  R["Device sets interrupt request flip-flop"] --> J{"Unmasked, interrupts enabled, instruction finished?"}
  J -- "No" --> R2["Continue the current program, request is held"]
  J -- "Yes" --> H["Interrupt response (hardware, implicit interrupt instruction):<br/>disable interrupts; save the return point (PC) and state;<br/>identify the source, obtain the entry of the service routine"]
  H --> S1["Save context (general registers)"]
  S1 --> S2["(If nesting is allowed) set new mask word, enable interrupts"]
  S2 --> S3["Service: exchange data with the device, clear the device's request"]
  S3 --> S4["Disable interrupts, restore context and mask word"]
  S4 --> S5["Enable interrupts, return from interrupt (restore the return point)"]
```

- The interrupt response is done by hardware and amounts to an invisible "implicit interrupt instruction": disable interrupts (so that saving the return point cannot be interrupted), save the return point (the address of the next instruction to execute) and the program state, identify the interrupt source, and go to the service routine. In RISC-V these actions are: `mepc` ← PC, `mcause` ← cause, `mstatus.MPIE` ← MIE, MIE ← 0, and PC ← the entry given by `mtvec`.
- The interrupt handling is done by software, that is, the **interrupt service routine**: save the context (the registers the routine will use), exchange data with the device or do other processing, restore the context, execute the return-from-interrupt instruction (`mret` in RISC-V, `iret` in x86), restore the return point and the interrupt-enable state, and return to the interrupted program.

Besides the data, status, and control registers, a device interface that supports interrupts also includes the following parts:

| Component | Function |
|---|---|
| Interrupt request register (IRR) | Records the requests of the interrupt sources; set when there is a request, until it is acknowledged or cleared |
| Interrupt mask register (IMR) | Set by software to allow or mask interrupts; masked requests do not take part in priority resolution |
| Priority queuing circuit | Among the unmasked requests, selects by fixed or programmable priority the one to serve now, and supplies the interrupt number |
| Data buffer register | Temporarily holds the data and status exchanged between device and CPU during service |
| Interrupt control and status logic | Maintains the enable bits, the trigger mode (level or edge), the interrupt in service, the end of service (EOI), and so on, and coordinates the **handshake** with the CPU |
| Device selection circuit | Generates the chip-select signal by address decoding so that the CPU can access the registers above |
| Interrupt vector | The mapping from interrupt number to the entry address of the service routine (the vector table is in main memory; the interface only has to supply the interrupt number) |

### 17.4.4. Nested Interrupts

**Definition 17.4.3 (Nested Interrupt)** The situation in which, while executing an interrupt service routine, the CPU responds to another interrupt request of higher priority, turns to execute the new service routine, and returns to the interrupted service routine after it finishes, is called a **nested interrupt**, also called a multilevel interrupt.

To implement nesting, the service routine must re-enable interrupts after saving its context; to let only interrupts of higher priority interrupt it, it must at the same time set a new mask word that masks the interrupt sources of the same and lower priority. Every level of nesting saves a set of return points and contexts on the stack, so the depth of nesting is limited by the stack space. The trap hardware of RISC-V saves only one level (`mepc`, `mstatus.MPIE`), so the service routine must first store them on the stack before enabling interrupts in order to support nesting ([4.10.10](/4.10.10)).

The order of hardware priority resolution is called the response priority, and it is fixed by the circuit; the order in which the service routines actually complete is called the processing priority, and it can be changed by software through mask words: in the mask word of service routine $i$, the sources that should be allowed to interrupt $i$ are set to "unmasked" and the rest to "masked".

**Example 17.4.1** Three devices have response priorities 1 > 2 > 3. The desired processing priority is now 1 > 3 > 2. What mask words should the service routines set? If devices 2 and 3 request at the same time, describe the execution of the CPU.

In a mask word 1 means masked, and the bit order is device 1, 2, 3:

| Service routine | Devices allowed to interrupt it | Mask word |
|---|---|---|
| Device 1 | None | 111 |
| Device 2 | 1, 3 | 010 |
| Device 3 | 1 | 011 |

When devices 2 and 3 request at the same time, device 2 is acknowledged first by response priority and service routine 2 is entered. After it saves the context, sets the mask word 010, and enables interrupts, the request of device 3 is not masked and is acknowledged at once, interrupting service routine 2; service routine 3 runs to the end with mask word 011 and returns to service routine 2, which continues; when service routine 2 finishes it returns to the main program. The service of device 3 completes before that of device 2, realizing the processing priority 3 > 2. If device 1 requests in the meantime, it is not masked in any service routine and immediately interrupts the current one.

:::

### 17.4.5. Interrupt Controllers: From the 8259A to the PLIC

Putting the interrupt request register, mask register, priority circuit, and vector logic into a separate chip gives a programmable **interrupt controller**.

- 8259A (Intel, from 1976, a historical device): 8 interrupt inputs IR0-IR7, with an internal interrupt request register IRR, in-service register ISR, and interrupt mask register IMR, and a priority resolution circuit; it sends INT to the CPU, the CPU acknowledges with two INTA cycles, and in the second cycle the 8259A puts the interrupt type number on the data bus; when the service routine ends it sends the 8259A an EOI command that clears the corresponding bit in the ISR. One master can cascade 8 slaves, managing up to 64 interrupt sources; the IBM PC/AT used one master and one slave for 15 usable interrupts (IRQ0-IRQ15).
- APIC (the x86 Advanced Programmable Interrupt Controller): every processor core has a local APIC that receives interrupts and manages the core's timer and inter-processor interrupts (IPI); the interrupt lines of external devices go to the I/O APIC, which sends the interrupts as messages to the designated core; x2APIC switched to access through MSRs and enlarged the processor numbers.
- MSI and MSI-X (PCI 2.2 and PCIe): without dedicated interrupt lines, a device raises an interrupt with an ordinary memory write (writing agreed data to an agreed address), which the interrupt controller intercepts and converts into an interrupt to some core. MSI-X allows a device up to 2048 interrupt vectors; for example, NVMe drives and multiqueue network adapters give every queue one vector, delivered to different cores. PCIe has no physical INTx lines any more, and legacy interrupts are also emulated with messages.
- RISC-V platforms: timer and software interrupts are generated by the CLINT/ACLINT; interrupts of external devices are collected by the PLIC (platform-level interrupt controller), which assigns a priority to every interrupt source and an enable bit and priority threshold to every **privilege level** of every **hart**; the processor obtains the interrupt number and ends service by reading and writing the "claim/complete" registers of the PLIC (memory-mapped). In the newer AIA specification, the IMSIC lets devices send interrupts directly to the harts as MSIs, and the APLIC converts wired interrupts into MSIs. The privilege-level details of these controllers are in [4.10.10](/4.10.10).

### 17.4.6. Cost and Applicability of Interrupt-Driven I/O

Interrupt-driven I/O saves the CPU's waiting time, but every interrupt pays the cost of response and of saving and restoring the context; on a modern processor, interrupting the running program also flushes the pipeline and pollutes the cache and TLB, so the actual cost is often hundreds to thousands of cycles.

**Example 17.4.2** Take the processor of Example 17.3.1. A device transfers data at $2\,\mathrm{MB/s}$ and generates an interrupt for every 4 bytes transferred, and each interrupt (including the data transfer) costs 500 cycles. (1) What fraction of CPU time do the interrupts take when the device transfers continuously? (2) What if the device transfers data only 5% of the time? (3) What about a $1\,\mathrm{GB/s}$ device?

(1) There are $5 \times 10^5$ interrupts per second, $5 \times 10^5 \times 500 = 2.5 \times 10^8$ cycles, which is 12.5%, comparable to polling (slightly higher).

(2) An idle device generates no interrupts, so the cost is only $12.5\% \times 5\% = 0.625\%$, whereas polling must keep its polling frequency even when the device is idle and is always 10%. This is the main advantage of interrupt-driven I/O.

(3) There are $2.5 \times 10^8$ interrupts per second, requiring $1.25 \times 10^{11}$ cycles, which is likewise impossible. A high-speed device must transfer a large block of data at a time instead of interrupting once per word.

:::

Interrupt-driven I/O is therefore suitable for devices with low transfer speed, small data volume, and requests that arrive at random (keyboards, mice, serial ports, timers); it disturbs the CPU considerably and is unsuitable for high-speed block transfers.

## 17.5. Direct Memory Access

### 17.5.1. The DMA Controller

**Direct memory access** (DMA) sets up between I/O devices and main memory a direct data path controlled by dedicated hardware, used to transfer data in groups between high-speed devices and main memory. The transfer is controlled by the DMA controller itself and does not pass through the CPU's registers; the CPU only initializes the DMA controller by a program before the transfer starts (preprocessing) and does the postprocessing through an interrupt after the transfer ends. It requires the main memory to support block transfer, and the DMA controller must be able to become a bus master ([4.10.16](/4.10.16)).

The components of a DMA controller are as follows:

| Component | Function |
|---|---|
| Memory address register (MAR) | Holds the main-memory address of the data to be exchanged, incremented by 1 (or by the word length) after every word (byte) |
| Word counter (WC) | Records the number of words still to be transferred, decremented by 1 per transfer, and signals "transfer finished" when it reaches 0 |
| Data buffer register (DBR) | Temporarily holds the data of each transfer |
| Device address register (ADR) | Holds the device code of the I/O device, or the addressing information of the storage area on the device (such as the **sector** number of a disk) |
| Control/status register (CSR) | Sets control bits such as the transfer direction (memory → device or device → memory), start, and interrupt enable, and reflects status such as ready, error, and done |
| DMA control logic | Receives DMA requests from the device, requests the bus from the CPU and receives the grant, initiates reads and writes in the proper direction once it has the bus, and drives the registers to work together |
| Interrupt logic | Sends an interrupt to the CPU when the transfer completes or fails, with the cause recorded in the CSR |

There is a pair of request/response handshake signals between the DMA controller and the CPU, and between the DMA controller and the device: the device sends a DMA request to the DMA controller, the DMA controller sends a bus request (HOLD or BR) to the CPU (or to the **bus arbitration** unit), starts moving data after the response (HLDA or BG), and at the same time sends a DMA acknowledge to the device.

### 17.5.2. The DMA Transfer Sequence

```mermaid
flowchart TD
  P["Preprocessing (CPU runs a program):<br/>main-memory start address to MAR, device address to ADR,<br/>word count to WC, set direction, start the device"] --> W["CPU continues the main program"]
  W -.-> Q{"Device has data? (DMA request)"}
  Q -- "Yes" --> G["DMA controller requests the bus and is granted"]
  G --> T["Data transfer (DMA hardware):<br/>MAR to the address bus, data moves between device and memory;<br/>MAR + 1, WC - 1"]
  T --> E{"WC = 0?"}
  E -- "No" --> Q
  E -- "Yes" --> I["Interrupt request to the CPU"]
  I --> F["Postprocessing (interrupt service routine):<br/>check for errors, end this transfer or start the next"]
```

In the transfer of the whole data block the CPU executes only the two pieces of preprocessing and postprocessing programs, and every word in between is moved by the DMA hardware, while the CPU goes on executing its own program (only occasionally having to yield the bus). Compared with interrupt-driven I/O, which runs a service routine for every word transferred, DMA interrupts only once per data block.

### 17.5.3. How DMA Uses the Bus

The DMA controller shares main memory (and the bus) with the CPU, and there is a conflict when both want to access memory at the same time. There are three ways to resolve the conflict:

- Halting the CPU's memory access (exclusive mode): when a device wants to transfer a batch of data, the DMA controller sends a request to the CPU, and after obtaining control of the bus transfers the whole batch continuously, then notifies the CPU and returns control of the bus to it. Control is simple and suits devices with a high data rate; but the CPU cannot access memory during the transfer, and the interval between two moments at which the device has data ready is usually much longer than a memory cycle, so during that time the bus is held but not used and the potential of the main memory is not fully exploited.
- Cycle stealing: see the definition below.
- DMA and CPU interleaved access: one CPU cycle is divided into two time slices, one reserved for the DMA controller's memory access and the other for the CPU's, and the two use main memory in turn, without the process of requesting, establishing, and returning control of the bus. Neither the CPU nor the DMA is affected, but the access cycle of main memory must not exceed half a CPU cycle, and the hardware logic is more complex.

**Definition 17.5.1 (Cycle Stealing)** When the I/O device has no DMA request, the CPU accesses main memory as the program requires; as soon as the device has a DMA request, the DMA controller "steals" one or a few memory cycles from the CPU to complete one data transfer and then returns the bus to the CPU. This kind of DMA is called **cycle stealing**.

In cycle stealing, if the CPU also wants to access memory at that moment, DMA has priority and the CPU is delayed by one memory cycle; if the CPU is executing an operation that does not access memory (arithmetic, or an access that hits the cache), the stealing has no effect on the CPU. It balances the speed of the I/O device with the efficiency of main memory and is the most commonly used mode. Every steal must request and return the bus, which has some overhead.

![Allocation of memory cycles under the three ways DMA uses the bus: the device has one word ready every 4 memory cycles (arrows above). When the CPU is halted, DMA holds the bus from the first word to the last, and most cycles in between are useless; cycle stealing takes one cycle only when the device has a word; interleaving splits every cycle in two, and the DMA slice is idle when there is no data.](./plots/dma-modes.py)

### 17.5.4. Problems of DMA

DMA lets a device access main memory directly, bypassing the CPU, which brings two problems.

- Virtual addresses and **physical addresses**: a device accesses main memory with physical addresses. A buffer that is contiguous in **virtual addresses** in the program may be scattered over non-contiguous physical page frames. One approach is for the driver to split the buffer into several regions of contiguous physical addresses and hand the device a scatter-gather list ([4.11.8](/4.11.8#sec-8.1.3)), pinning these pages in main memory during the transfer; the other is to add an **address translation** unit, the IOMMU, between the device and main memory, so that the device uses its own "I/O virtual addresses", which the IOMMU translates by walking page tables as an MMU does, while also restricting the device to the regions it is authorized to access (Intel VT-d, AMD-Vi, ARM SMMU, and the RISC-V IOMMU specification).
- Cache coherence: the CPU accesses main memory through the cache while DMA accesses it directly, so the data the two see may be inconsistent. When DMA reads from main memory (output to the device), the latest data may still be in the CPU's write-back cache while main memory holds the old; after DMA writes into main memory (input from the device), the cache may still hold old copies of those addresses. There are three kinds of remedies: software maintenance, in which the driver writes back the relevant cache blocks before starting an output DMA and invalidates the relevant cache blocks after an input DMA completes (common on embedded ARM and RISC-V platforms); making the DMA buffer non-cacheable or using a write-through cache, at the cost of slower CPU access to the data; and hardware maintenance, in which DMA accesses go through the cache coherence mechanism and snooped or queried caches automatically supply or invalidate data (DMA of PCIe devices on x86 platforms is coherent by default, and Intel's DDIO even lets the network adapter write data directly into the last-level cache). For the protocols see **cache coherence** in [4.10.13](/4.10.13).

### 17.5.5. Modern DMA: Bus Mastering and Descriptor Rings

A traditional PC had a separate DMA controller chip (Intel 8237) that provided a few DMA channels for several slow devices, called third-party DMA. Today's high-speed devices (network adapters, NVMe drives, graphics cards) are themselves PCIe **bus masters**, with built-in DMA engines that issue memory read and write transactions directly, called bus-mastering DMA.

The device and the driver exchange work through a ring-shaped descriptor queue in main memory (descriptor ring):

1. The driver prepares a data buffer in main memory and writes a descriptor (the physical or I/O virtual address of the buffer, the length, flags) into a free slot of the ring;
2. The driver writes the device's "doorbell" register (one memory-mapped I/O write) to tell the device that the tail pointer of the ring has advanced;
3. The device reads the descriptor by DMA and then reads or writes the data buffer by DMA according to it;
4. The device writes the completion status back to the completion queue (or to a status bit in the descriptor) and raises an MSI-X interrupt; when interrupts are very frequent the device coalesces them, or the driver switches to polling.

The submission queue and completion queue of NVMe have exactly this structure ([4.10.15](/4.10.15)). One doorbell write by the CPU can thus hand a batch of requests to the device, the device can process many requests at the same time, and the CPU is interrupted only when a batch completes. For details on the driver side see [4.11.8](/4.11.8#sec-8.1.3).

**Example 17.5.1** An NVMe SSD reads data at $1\,\mathrm{GB/s}$, each DMA transfer being 16 KiB. Setting up each transfer (filling the descriptor, writing the doorbell) takes 1000 cycles, and handling the completion interrupt takes 500 cycles. The processor has a clock rate of $2\,\mathrm{GHz}$; ignoring the effect of DMA and CPU contending for memory, what fraction of CPU time is spent on this drive?

There are $10^9/16\,384 \approx 61\,000$ transfers per second, each costing 1500 cycles, for a total of $9.2 \times 10^7$ cycles per second, which is 4.6%. Compared with Examples 17.3.1 and 17.4.2, the same device could not be served at all by polling or by per-word interrupts.

:::

DMA disturbs the CPU moderately: the CPU is needed only at initialization and at the end, and some memory cycles are stolen during the transfer. Its limitations are that one DMA controller (channel) serves only one transfer of one device at a time, that several DMA controllers working at the same time may contend for the bus, and that every transfer needs CPU initialization, which makes it hard to manage large numbers of high-speed devices that need complex control.

## 17.6. I/O Channels and Peripheral Processors

### 17.6.1. I/O Channels

**Definition 17.6.1 (I/O Channel)** An independent component in a computer system that manages and controls peripherals in place of the CPU and can execute a limited set of I/O instructions (channel commands), a kind of dedicated I/O processor, is called an **I/O channel**.

Channels were introduced by IBM in the late 1950s and took their final form in System/360 (1964). The CPU names a channel and a device with one I/O instruction (such as SIO, start I/O, of System/360) and gives the address in main memory of a channel program; the channel then independently fetches and executes the channel command words (CCWs) of the channel program, each command specifying the operation (read, write, control, transfer), the main-memory buffer address, and the byte count, and notifies the CPU by an interrupt when it finishes. Compared with DMA, the features of a channel are that one channel connects several devices (one to many), can adapt to devices of different speeds and kinds, and several devices can work in parallel; the CPU needs to start only one channel program to complete a series of I/O operations.

The functions of a channel are:

1. Select a designated peripheral and connect it to the system as the CPU requires, and issue operation commands to the peripheral and initialize it;
2. Specify the position from which the peripheral reads and writes information and the main-memory buffer address for exchanging information with the peripheral;
3. Control the data exchange between peripheral and main memory;
4. Specify the operation at the end of a data transfer, check the status of the peripheral, and report to the CPU.

By the way data is transferred, there are three kinds of channels:

| Type | Mode of operation | Suitable devices | Maximum flow of the channel |
|---|---|---|---|
| Byte-multiplexer channel | A simple shared channel that serves several devices in turn, byte by byte, in time sharing | Many low- and medium-speed character devices (terminals, printers) | Sum of the device data rates $\sum_i f_i$ |
| Selector channel | Serves only one device at a time, which monopolizes the whole channel and transfers data blocks in group mode | High-speed devices (disks) | Data rate of the fastest device $\max_i f_i$ |
| Block-multiplexer channel | A combination of the two: serves several high-speed devices in time sharing, block by block, and can transfer for one device while another seeks | Several high-speed devices | $\max_i f_i$ |

**Example 17.6.1** A byte-multiplexer channel connects 5 devices with data rates of 20, 15, 10, 8, and 5 KB/s. What must the flow of the channel be at least? What if it is instead a selector channel connecting two disks ($2\,\mathrm{MB/s}$ and $1.5\,\mathrm{MB/s}$)?

A byte-multiplexer channel serves all devices at the same time, so its flow must be at least $20 + 15 + 10 + 8 + 5 = 58\,\mathrm{KB/s}$. A selector channel serves only one device at a time, so its flow must be at least the larger of the two, $2\,\mathrm{MB/s}$.

:::

Today, channels exist mainly in IBM Z mainframes: their channel subsystem uses dedicated processors to manage thousands of channel paths and connects storage and peripherals through FICON (based on Fibre Channel), which is one reason mainframes can sustain an extremely high I/O **throughput**. PCs and servers have no component called a "channel"; the equivalent is the intelligent controller: the controller of an NVMe SSD, a RAID card, and a smart network adapter each have their own processors that execute commands the host has placed in main-memory queues, and the CPU hands over a batch of work with a single doorbell write, which is exactly the idea of the channel.

### 17.6.2. Peripheral Processors

**Definition 17.6.2 (Peripheral Processor)** A general-purpose processor, independent of the main processor, dedicated to input/output work is called a **peripheral processor**, also called an I/O processor.

A peripheral processor goes a step further than a channel: it has its own instruction set and memory (or shares main memory with the host) and can independently perform I/O control, code conversion, format processing, data checking, and so on, interacting with the host through a channel-like interface. One that can execute only I/O commands and shares main memory with the host is called a channel-type processor; only one with independent memory that can run complete programs is a true peripheral processor. The CDC 6600 (1964) used 10 peripheral processors to take over all I/O and most of the operating system's work so that the central processor could concentrate on computation. Today's data processing units (DPUs) and smart network adapters run multicore ARM processors that offload the network stack, storage protocols, and security functions from the host, and can be seen as the modern form of peripheral processors.

## 17.7. Comparison of I/O Techniques and I/O System Design

### 17.7.1. Comparison

| | Programmed I/O | Interrupts | DMA | I/O channel | Peripheral processor |
|---|---|---|---|---|---|
| Who moves the data | CPU executes a program | CPU executes a service routine | DMA hardware | Channel executes a channel program | Peripheral processor |
| When the CPU takes part | Throughout (including waiting) | One interrupt per data unit | Once per data block (initialization and end) | Once per group of I/O operations | Rarely |
| CPU and device in parallel | No | Yes | Yes (with memory-cycle contention) | Yes | Yes |
| Response | When the program polls | At instruction boundaries | Between memory cycles (does not wait for the instruction to end) | - | - |
| Hardware cost | Lowest | Low | Medium | High | Highest |
| Suitable for | Low-speed, simple devices, or polling at very low latency | Low-speed devices with random requests | Devices with high-speed block transfers | Complex I/O of many devices (mainframes) | I/O subsystems of large systems |

Note that a DMA request can be acknowledged between memory cycles without waiting for the current instruction to finish: DMA only borrows the bus, does not change the program state of the CPU, and needs no context saving, whereas an interrupt turns to execute another piece of program and must be acknowledged at an instruction boundary.

From programmed I/O to peripheral processors, the hardware becomes more and more complex, the burden on the CPU lighter and lighter, and the degree of parallelism between data transfer and CPU computation higher and higher. Real computers use several techniques at once: DMA moves the data, interrupts report completion, and polling is used in the start-up phase and where latency must be extremely low.

### 17.7.2. Considerations in I/O System Design

- Performance: consider both **throughput** (how much data or how many operations are completed per unit time) and **response time** (the latency of one operation), which often conflict (for example, coalescing interrupts raises throughput but increases latency); adapt to the performance differences among all kinds of devices; consider hardware, operating system, and drivers together; and allow for improvements in device performance.
- **Scalability**: allow more devices to be attached.
- Adaptability: the presence or absence of devices (hot plugging) and device failures must not affect the whole system.
- A uniform interface: devices are of many kinds, the parts directly related to a device are concentrated in the driver, and the operating system tries to provide a uniform abstraction for devices of the same kind (virtual devices, such as the block and character devices of Unix); see [4.11.8](/4.11.8).

The performance of I/O is often overlooked, but it determines the performance of the whole system.

**Example 17.7.1** A program runs for 100 s, of which 90 s is CPU time and 10 s is I/O time (not overlapped). If over the next 10 years the CPU speed doubles every two years while the I/O time stays unchanged, what is the running time of the program after 10 years? What fraction is I/O?

In 10 years the CPU speeds up by $2^5 = 32$ times, so the CPU time is $90/32 = 2.8\,\mathrm{s}$ and the total time is $12.8\,\mathrm{s}$, only 7.8 times faster; the fraction of I/O rises from 10% to $10/12.8 = 78\%$. This is a direct consequence of **Amdahl's law**: the part of the system that is not improved eventually determines the overall performance.

:::

## Summary

- I/O devices are "many, miscellaneous, and unequal", with data rates spanning more than nine orders of magnitude; the I/O system must solve the problems of control method, transfer method, and data conversion.
- I/O ports (data, status, and control registers) have two kinds of addressing: memory-mapped I/O uses ordinary memory-access instructions and needs guarantees of non-cacheability and access order; port-mapped I/O (Definition 17.2.1) uses dedicated I/O instructions (`in`/`out` on x86). RISC-V has only memory-mapped I/O.
- Programmed I/O relies on polling; the hardware is simplest, but the CPU busy-waits and the cost grows linearly with the data rate (Example 17.3.1), so it suits only low-speed devices or situations where latency must be extremely low.
- Interrupt-driven I/O (Definition 17.4.1) lets CPU and device work in parallel; interrupt masking (Definition 17.4.2) and priority resolution decide which request to acknowledge; the response conditions are unmasked, interrupts enabled, and instruction finished; the response is done by hardware and the handling by the interrupt service routine. Nested interrupts (Definition 17.4.3) use mask words to separate processing priority from response priority (Example 17.4.1). Interrupt controllers evolved from the 8259A to the APIC, MSI/MSI-X, and the RISC-V PLIC/AIA. When the device is idle the cost of interrupts is far below that of polling, but per-word interrupts still cannot serve high-speed devices (Example 17.4.2).
- In DMA the controller (MAR, WC, DBR, ADR, CSR, control and interrupt logic) transfers blocks between device and main memory while the CPU does only preprocessing and postprocessing; the ways of using the bus are halting the CPU's memory access, cycle stealing (Definition 17.5.1), and interleaved access. DMA must handle physical addresses (scatter-gather, IOMMU) and cache coherence; today's devices are bus masters and work through descriptor rings in main memory and doorbell registers (Example 17.5.1).
- An I/O channel (Definition 17.6.1) executes channel programs and manages devices one-to-many, in three kinds: byte-multiplexer, selector, and block-multiplexer; a peripheral processor (Definition 17.6.2) is an independent I/O processor. Their ideas live on in mainframe channels, intelligent controllers, and DPUs.
- Each technique in turn hands more work to dedicated hardware; when I/O does not get faster together with the CPU it becomes the bottleneck by Amdahl's law (Example 17.7.1).

## Questions

1. Why must the registers of memory-mapped I/O be non-cacheable? If the status register of a device were cached, what would happen to the polling loop above?

   **Answer** The value of a device register is changed by the device, whereas the cache exchanges data with main memory only when the CPU accesses it and cannot see changes on the device side. If the status register is cached, the first read of the polling loop loads "busy" into the cache, and every later read hits the cache and reads "busy"; even though the device has long been ready, the loop never ends. Writes have the same problem: a write-back cache would leave the write to the data register in the cache where the device never receives it, and several writes to the same address (sending several characters in a row) might be merged into one. So I/O address regions are marked in hardware as non-cacheable, non-mergeable, and strongly ordered, and on the compiler side `volatile` prevents register allocation and optimization.
2. A device produces one word of data every $10\,\mu\mathrm{s}$, and it must be taken away before the next word arrives. The CPU has a clock rate of $1\,\mathrm{GHz}$, one poll takes 200 cycles, and one interrupt (including the transfer) takes 800 cycles. (a) What percentage of CPU time do polling and interrupts take? (b) What if the device has data only 10% of the time?

   **Answer** (a) There are $10^5$ words per second. Polling must poll at least once every $10\,\mu\mathrm{s}$ at 200 cycles each, taking $10^5 \times 200 / 10^9 = 2\%$ (more if polling is made more frequent to guarantee no data loss). Interrupts occur once per word and take $10^5 \times 800/10^9 = 8\%$. When the device works continuously, polling is actually cheaper.

   (b) Polling does not know when the device has data and must still poll at the same frequency, so it is still 2%; interrupts occur only when there is data and drop to $8\% \times 10\% = 0.8\%$. The more idle the device, the more favorable interrupts are.
3. In Example 17.4.1, what happens if device 2 requests while device 3 is being served? If the desired processing priority is 3 > 1 > 2, how should the mask words be set?

   **Answer** The mask word 011 of service routine 3 masks device 2, so the request of device 2 stays in the request register and can be acknowledged only after service routine 3 ends and the mask word is restored.

   For processing priority 3 > 1 > 2: service routine 3 allows no device to interrupt it, so its mask word is 111; service routine 1 allows only device 3 to interrupt, so its mask word is 110; service routine 2 allows 1 and 3 to interrupt, so its mask word is 010 (bit order device 1, 2, 3, with 1 meaning masked).
4. Why can a DMA request be acknowledged in the middle of an instruction, while an interrupt request can be acknowledged only at the end of an instruction?

   **Answer** DMA borrows only one or a few memory cycles and changes no register of the CPU and no flow of program execution; in the stolen cycle the CPU merely delays its memory access and then continues from where it was, so no context needs to be saved and the bus can be yielded between any two memory cycles. An interrupt, however, turns to execute another piece of program and must save a precise return point: if it left in the middle of an instruction, it could not determine on return which parts of the instruction had already been completed, so it is acknowledged only at instruction boundaries (the precise instruction boundary in a pipeline).
5. A DMA device transfers by cycle stealing, stealing one memory cycle ($50\,\mathrm{ns}$) every $1\,\mu\mathrm{s}$. The CPU has a cache, makes 0.02 memory accesses per instruction on average (the rest hit the cache), has a CPI of 1, and a clock rate of $2\,\mathrm{GHz}$. Estimate roughly how much cycle stealing slows the CPU.

   **Answer** The CPU executes $2 \times 10^9$ instructions per second and makes $4 \times 10^7$ memory accesses, that is, one every $25\,\mathrm{ns}$ on average. DMA occupies main memory for $50\,\mathrm{ns}$ every $1\,\mu\mathrm{s}$, which is 5% of the memory time. The probability that a CPU access conflicts with DMA is about 5%, and on a conflict it waits on average about half a DMA cycle, $25\,\mathrm{ns}$, that is, an extra $0.05 \times 25 = 1.25\,\mathrm{ns}$ per access on average; the $4 \times 10^7$ accesses per second then add up to $0.05\,\mathrm{s}$, and the CPU is slowed by about 5%. If the CPU makes fewer memory accesses (a higher cache hit rate), the effect shrinks proportionally. (This is a rough estimate; a real processor can also hide part of the wait with **out-of-order execution**.)
6. A network adapter receives Ethernet frames at $10\,\mathrm{Gb/s}$, each frame being 1500 bytes. If every frame causes an interrupt costing $2\,\mu\mathrm{s}$, what fraction of CPU time is spent handling interrupts? How can it be reduced?

   **Answer** There are $10^{10} / (1500 \times 8) \approx 8.3 \times 10^5$ frames per second, and the interrupt cost is $8.3 \times 10^5 \times 2\,\mu\mathrm{s} = 1.67\,\mathrm{s}$, more than the whole time of one core (167%). Ways to reduce it: interrupt coalescing (one interrupt per several frames or per time interval); after one interrupt is received, disabling interrupts and polling until the queue is empty (NAPI in Linux); multiple queues with MSI-X to assign different flows to several cores; and using larger frames (jumbo frames), or having the adapter merge several small packets into a large one before handing it to the host (receive coalescing).
7. (Open question) Some say, "DMA and channels let the CPU and I/O run in parallel, so I/O no longer affects performance." Is this statement correct?

   **Answer** Not entirely. DMA and channels remove the cost of the CPU moving the data and let the CPU do other things while I/O is in progress, but only if there is something else to do: if the next step of the program depends on the data of this I/O (a file must be read before it can be processed), the CPU can still only wait, and the waiting time is determined by the latency and bandwidth of the device. Multiprogramming or asynchronous I/O can fill this time with other processes or other requests, which raises the throughput of the system but does not shorten the response time of a single job. In addition, DMA contends with the CPU for memory bandwidth, and heavy I/O can slow memory-intensive programs; interrupts and completion handling also cost something. By Amdahl's law, the faster the CPU, the more the I/O time that cannot be parallelized becomes the bottleneck (Example 17.7.1), which is why storage keeps moving from hard disks to SSDs and from SATA to NVMe.
