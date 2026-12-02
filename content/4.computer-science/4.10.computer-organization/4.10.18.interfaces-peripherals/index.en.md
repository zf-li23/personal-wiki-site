---
title: Interfaces and Peripheral Devices
description: "Basic functions of an interface and the structure of a programmable interface; serial communication: simplex and duplex, synchronous and asynchronous, the start-stop frame format, baud rate and oversampling, tolerable baud rate error, the registers and polled transmission and reception of the 8251A (historical) and the 16550 UART, a serial transmitter and Wishbone register interface in SystemVerilog, RS-232, RS-485, SPI, and I2C; USB: tiered-star topology, physical layer and versions (up to USB4 v2 and USB PD 3.1), the four transfer types, packets and transactions, frames and microframes, enumeration; keyboard matrix scanning, debouncing, and scan codes, the optical mouse, and capacitive touchscreens; dot-matrix displays and the capacity and bandwidth of the framebuffer, CRT (historical), TFT-LCD, OLED, HDMI and DisplayPort; the working process of a laser printer."
source_hash: 6a2d25041647
---

The previous two chapters discussed how a processor exchanges data with devices: over which **bus** ([4.10.16](/4.10.16)) and by what means the transfer is controlled (**polling**, interrupts, DMA; [4.10.17](/4.10.17)). The bus is shared by many devices and its signals, timing, and protocol are uniform; the devices themselves differ enormously: some send and receive bit by bit, some move blocks, some are mechanical, some are optoelectronic. The component that joins the two is the interface. This chapter first discusses the functions and structure of interfaces, then two of the most widely used serial interfaces, the start-stop asynchronous serial port (UART) and USB, and finally a few typical input and output devices: keyboards, mice, touchscreens, displays, and printers. The registers of the serial port already appeared in the polling example of [4.10.17](/4.10.17#sec-17.2); it is also the only I/O channel of the experimental computer in the next chapter, [4.10.19](/4.10.19).

## 18.1. Functions and Structure of Interfaces

### 18.1.1. Layers of the I/O System

An I/O system has four parts:

- Control method: the mechanism by which the processor manages I/O ([4.10.17](/4.10.17));
- Bus: the common path that carries the data ([4.10.16](/4.10.16));
- Interface: the component connecting the bus to the external device;
- Device: carries out the I/O task, converting digital signals into signals that people or other systems can perceive (light, sound, mechanical motion), or the reverse. A device is often a synthesis of electronics, mechanics, optics, chemistry, and other disciplines.

Interfaces are necessary because the bus is shared by many devices and obeys a uniform protocol, while devices differ greatly: in data format (serial or parallel, characters or blocks), in speed (a keyboard produces a dozen bytes per second, a network card tens of GB per second), and in voltage levels and timing. The interface hides these differences so that the processor can access every device in the same way (reading and writing a few registers).

**Definition 18.1.1 (I/O Interface)** The component located between the system bus and an external device that matches the two in address recognition, data buffering, format and level conversion, and the exchange of status and control information, so that the processor can access the device in a uniform way, is called an **I/O interface**, also called a device controller or I/O controller.

### 18.1.2. Basic Functions of an Interface

| Function | Description |
|---|---|
| Device identification (address decoding) | Each device is assigned several port addresses; the interface recognizes the address on the bus to decide whether this device is being accessed and which register |
| Control and communication | Receives commands from the processor (the **bus master**) and passes them to the device, and reports the device status (ready, busy, error) to the processor |
| Data buffering | Holds data in registers or a FIFO to match the speed difference between processor and device |
| Format conversion | Conversion between serial and parallel (with a **shift register**), packing and unpacking data, adding start and stop bits, parity bits, or packet headers according to the protocol |
| Level conversion | Converts the logic levels of the bus to the levels required by the device or cable (such as $\pm 12\,\mathrm{V}$ for RS-232, or differential signaling for USB) |
| Interrupt and DMA support | Raises an interrupt request when the device is ready or done, sends requests to the DMA controller, or acts itself as the **bus master** to perform DMA ([4.10.17](/4.10.17)) |

The last point means that which I/O method the processor can use is largely determined by the capability of the interface: an interface with only a status register can only be polled; only an interface that can raise interrupt requests can be used with interrupts; only an interface with its own DMA engine can transfer blocks without occupying the processor.

### 18.1.3. Structure of a Programmable Interface

Early interfaces were designed specially for each device; later, general-purpose programmable interface chips appeared. General-purpose means that one chip can be used in many ways and for many I/O functions; programmable means that a control word can be written by instructions to set its mode of operation and parameters (character length, parity mode, baud rate, and so on). The 8251A (serial), 8255A (parallel), 8253 (timer), and 8259A (interrupt controller, [4.10.17](/4.10.17#sec-17.4.5)), which Intel designed for 8080/8086 systems, are typical of such chips. Today their functions are integrated into chipsets or systems on chip, but the internal structure and the way of programming have not changed in essence. A programmable interface usually contains the following:

```mermaid
flowchart LR
  BUS["System bus<br/>address, data, control"] --> DEC["Device identification<br/>(address decoding)"]
  BUS <--> DBUF["Data buffer registers<br/>(input, output)"]
  BUS --> CTRL["Control register"]
  BUS <-- STAT["Status register"]
  DEC --> DBUF
  DEC --> CTRL
  DEC --> STAT
  CTRL --> LOGIC["Control logic<br/>(format conversion, timing)"]
  LOGIC --> STAT
  DBUF <--> LOGIC
  LOGIC <--> DEV["External device"]
  LOGIC --> INT["Interrupt circuit"] --> IRQ["Interrupt request"]
```

All the processor sees is a few registers (I/O ports): it writes the control register to set the mode and start an operation, reads the status register to learn the state of the device, and reads and writes the data buffer register to exchange data. How these registers are addressed and with which instructions they are accessed is described in [4.10.17](/4.10.17#sec-17.2).

## 18.2. Serial Communication and the UART

### 18.2.1. Serial versus Parallel, Synchronous versus Asynchronous

**Definition 18.2.1 (Serial Communication)** Communication in which data are sent bit by bit in time order over one data line (or very few) is called **serial communication**; sending the bits of a datum simultaneously over several data lines is called parallel communication.

Serial communication needs simple wiring, is cheap, and reaches far; it sends fewer bits per unit time and makes up for this with a higher signaling rate. The parallel interfaces of earlier years (the Centronics printer port, the parallel ATA disk interface) have almost all been replaced by serial ones today, for the same reason that buses moved from PCI to PCIe: skew and crosstalk between parallel wires limit the clock frequency, whereas a serial signal on a differential pair can run at tens of gigabits per second ([4.10.16](/4.10.16#sec-16.10.1)).

By the direction in which data flow, communication falls into three kinds:

- *Simplex*: data can be sent in one direction only;
- *Half duplex*: data can be sent in both directions, but only one side may transmit at a time, for example two-wire RS-485;
- *Full duplex*: each side has its own transmitting and receiving hardware and data line, so data can be sent in both directions at once, for example the TxD and RxD lines of a UART.

By how the two sides determine the instant of each bit, there are two kinds:

- Synchronous transfer: both sides use the same clock. The clock may be sent on a separate signal line (external synchronization, such as the clock lines of SPI and I²C), or embedded in the data and recovered by the receiver from the signal transitions (as in USB and PCIe); character-oriented synchronous protocols insert agreed synchronization characters before a block of data, and the receiver starts receiving bit by bit once it finds them (internal synchronization).
- Asynchronous transfer: no clock is sent; the two sides agree only on the bit rate and the frame format. Each character carries its own start and stop bits, and the receiver realigns at the beginning of every character. The typical example is the UART.

### 18.2.2. Frame Format of Start-Stop Asynchronous Serial Communication

Asynchronous serial communication sends one character at a time, each character forming a frame; the line stays high (logic 1) when idle:

| Part | Bits | Purpose |
|---|---|---|
| Start bit | 1 | The line goes from the idle 1 to 0 and stays there for one bit time. The receiver detects this falling edge, starts its timing, and aligns the following bits |
| Data bits | 5–8 (8 is common) | Least significant bit first (LSB first) |
| Parity bit | 0 or 1 | Optional; detects a single-bit error with a **parity code** (odd or even parity) |
| Stop bits | 1, 1.5, or 2 | The line returns to high, marking the end of the frame and giving the receiver time to process and resynchronize |

The format is often written as "data bits, parity mode, stop bits", such as 8N1 (8 data bits, no parity, 1 stop bit) and 7E1 (7 data bits, even parity, 1 stop bit). A frame of 8N1 has 10 bits, of which useful data make up $8/10 = 80\%$.

![An 8N1 frame for the byte 0x12 = 0b00010010 (top): idle is 1, then the start bit 0, then the 8 data bits from the least significant one, 0, 1, 0, 0, 1, 0, 0, 0, then the stop bit 1; the triangles mark the sampling instants of the receiver, all at the center of a bit. The lower panel shows the receiver oversampling with a clock at 16 times the baud rate: after the falling edge of the start bit is detected, the 8th clock checks that the start bit is still 0 (rejecting glitches), and after that the line is sampled at the center of each bit, every 16 clocks](./plots/uart-frame.py)

### 18.2.3. Baud Rate and Sampling

**Definition 18.2.2 (Baud Rate)** The number of symbols (signal states) transmitted per second is called the **baud rate**, in baud (Bd).

Each symbol of a UART has only two levels, 0 and 1, and carries 1 bit, so its baud rate equals the bit rate ($\mathrm{b/s}$); when a symbol has several levels the two differ, for example PAM4 in PCIe 6.0 carries 2 bits per symbol ([4.10.16](/4.10.16#sec-16.10.2)). Common baud rates of asynchronous serial ports are 9600, 19200, 38400, 57600, and 115200 Bd.

The interface divides its own clock $f_{\mathrm{clk}}$ to generate bit timing. To find the center of each bit accurately, the receiver usually oversamples the line (*oversampling*) at $N$ times the baud rate ($N = 16$ or $8$), so that

$$
R_{\mathrm{s}} = \frac{f_{\mathrm{clk}}}{N \cdot D},
$$
where $R_{\mathrm{s}}$ is the baud rate, $N$ is the oversampling factor (also called the baud rate factor), and $D$ is the programmable divisor. Reception proceeds as follows:

1. The line is checked repeatedly with a clock at $N$ times the baud rate; a falling edge from 1 to 0 is taken as a possible start bit;
2. After another $N/2$ clocks, that is, at the center of the start bit, the line is checked again: only if it is still 0 is it accepted as a start bit, otherwise it is discarded as a noise glitch;
3. After that the line is sampled every $N$ clocks, giving the data bits and the parity bit in turn, and finally the stop bit is checked to be 1, otherwise a framing error is reported; many implementations sample three times near the center and take a majority vote to resist noise.

Every character is realigned at its start bit, so errors do not accumulate across characters; the clocks of the two sides need not share a source, only be close enough in frequency.

**Example 18.2.1** Compute the divisor and the error for 115200 Bd under several interface clocks ($N = 16$):

| $f_{\mathrm{clk}}$ | $f_{\mathrm{clk}} / (16 \times 115200)$ | Take $D$ | Actual baud rate | Error |
|---|---|---|---|---|
| $1.8432\,\mathrm{MHz}$ | $1$ | $1$ | $115200$ | $0$ |
| $11.0592\,\mathrm{MHz}$ | $6$ | $6$ | $115200$ | $0$ |
| $48\,\mathrm{MHz}$ | $26.04$ | $26$ | $115385$ | $+0.16\%$ |
| $50\,\mathrm{MHz}$ | $27.13$ | $27$ | $115741$ | $+0.47\%$ |

"Odd" crystal frequencies such as $1.8432\,\mathrm{MHz} = 16 \times 115200$ and $11.0592\,\mathrm{MHz} = 96 \times 115200$ are chosen precisely to obtain exact standard baud rates. Counting directly in system clock cycles without oversampling also works: at $50\,\mathrm{MHz}$ each bit takes $50 \times 10^6 / 115200 \approx 434.03$ cycles, so take 434 for an error of only $+0.007\%$; at $10\,\mathrm{MHz}$ each bit takes about $86.8$ cycles, so take 87 for an error of $-0.22\%$. With the 8N1 format, 115200 Bd transfers at most $115200 / 10 = 11\,520$ bytes per second.

:::

**Example 18.2.2** By how much may the baud rates of the two sides differ? Take the 8N1 format. The receiver aligns at the falling edge of the start bit and samples at the center of bit $k$, that is, $k + 0.5$ bit times (of the receiver) after the falling edge; the last sample is the stop bit, with $k = 9$. Let the relative error of the bit times of the two sides be $\delta$. At the last sample the accumulated offset is $9.5\,\delta$ bit times; as long as it is less than half a bit time, the sampling point still falls within the stop bit:

$$
9.5\,\lvert\delta\rvert < 0.5 \quad\Longrightarrow\quad \lvert\delta\rvert < 5.3\%.
$$
With 16-times oversampling, detecting the falling edge itself has an uncertainty of up to $1/16$ bit, so the margin becomes $(0.5 - 1/16)/9.5 \approx 4.6\%$; this total error is shared between transmitter and receiver, about $\pm 2\%$ each. So all the divisors in Example 18.2.1 are fine, whereas generating 115200 Bd from a $1\,\mathrm{MHz}$ clock ($D \approx 0.54$) is impossible.

:::

### 18.2.4. The 8251A

The 8251A is a programmable communication interface (USART, universal synchronous/asynchronous receiver-transmitter) that Intel designed in the late 1970s for 8080/8085 systems. It is no longer used today, but its programming model (mode word, command word, status word) is typical of programmable interfaces. Its main features:

- Synchronous mode: 5–8 bit characters, internal synchronization (automatic insertion and search of 1 or 2 sync characters) or external synchronization (a sync signal input on the SYNDET pin);
- Asynchronous mode: 5–8 bit characters, a clock of 1, 16, or 64 times the baud rate, 1, 1.5, or 2 stop bits, and recognition of false start bits;
- Full duplex, with double buffering in both transmitter and receiver; it detects parity errors, overrun errors (a new character arrives before the previous one has been taken), and framing errors (the stop bit is not 1).

The processor distinguishes control words from data with the C/$\overline{\mathrm{D}}$ pin. The first control word written after reset is the mode word, and all later ones are command words; reading the control port gives the status word:

| Bits | Mode word (asynchronous) | Command word | Status word |
|---|---|---|---|
| D7 D6 | Stop bits: `01` 1 bit, `10` 1.5 bits, `11` 2 bits (in synchronous mode, the number of sync characters and internal/external sync) | D7 EH search for sync characters; D6 IR internal reset (the mode word can be rewritten afterwards) | D7 DSR; D6 SYNDET |
| D5 D4 | D5 EP: 1 even parity, 0 odd parity; D4 PEN: 1 parity enabled | D5 RTS request to send; D4 ER clear error flags | D5 FE framing error; D4 OE overrun error |
| D3 D2 | Character length: `00` 5 bits … `11` 8 bits | D3 SBRK send break (TxD held low); D2 RxE enable receiver | D3 PE parity error; D2 TxEMPTY transmitter empty |
| D1 D0 | Mode: `00` synchronous; `01`, `10`, `11` asynchronous ×1, ×16, ×64 | D1 DTR data terminal ready; D0 TxEN enable transmitter | D1 RxRDY receiver ready; D0 TxRDY transmitter ready |

For example, the mode word for asynchronous, ×16, 8 data bits, no parity, 1 stop bit is `01 00 11 10` $=$ `0x4E`; the command word that enables transmission and reception, clears the error flags, and sets RTS and DTR is `0011 0111` $=$ `0x37`. Querying TxRDY of the status word before sending a character, and RxRDY before receiving, is the programmed direct control of [4.10.17](/4.10.17#sec-17.3.1).

### 18.2.5. The 16550 UART

**Definition 18.2.3 (Universal Asynchronous Receiver-Transmitter)** The interface component that converts data formats between a parallel processor bus and a start-stop asynchronous serial line, and sends and receives characters at a set baud rate and frame format, is called a **universal asynchronous receiver-transmitter** (UART), commonly a serial port.

The core of a UART is two **shift registers**: for transmission, the byte written by the processor is loaded in parallel, a start bit and a stop bit are added, and the bits are shifted out to TxD one by one; for reception, bits are shifted in from RxD one by one and, once a frame is complete, handed to the processor in parallel. The most widely used UART today is the one compatible with the National Semiconductor 16550A (1987), which adds 16-byte transmit and receive FIFOs to the earlier 8250. The serial port of a PC, the Linux `ttyS` driver, and the RISC-V `virt` platform of QEMU all emulate it. It has 8 byte-wide registers addressed by offset; when bit 7 of the line control register LCR, DLAB, is 1, offsets 0 and 1 access the divisor latch instead:

| Offset | Read (DLAB = 0) | Write (DLAB = 0) | DLAB = 1 |
|---|---|---|---|
| 0 | RBR receive buffer | THR transmit holding | DLL divisor low byte |
| 1 | IER interrupt enable | IER | DLM divisor high byte |
| 2 | IIR interrupt identification | FCR FIFO control | |
| 3 | LCR line control: word length, stop bits, parity, DLAB | LCR | |
| 4 | MCR modem control | MCR | |
| 5 | LSR line status | — | |
| 6 | MSR modem status | — | |
| 7 | SCR scratch | SCR | |

Baud rate $= f_{\mathrm{clk}} / (16 \times \text{divisor})$. Two bits of the line status register LSR are used most often for polled transmission and reception:

| LSR bit | Name | When 1 means |
|---|---|---|
| 0 | DR (data ready) | The receive buffer holds data to read |
| 1, 2, 3 | OE, PE, FE | Overrun, parity, and framing error |
| 4 | BI | A break was received |
| 5 | THRE | The transmit holding register is empty; the next byte can be written |
| 6 | TEMT | The transmitter is completely empty (the last bit has also been shifted out) |

Bit 0 of IER enables the "data received" interrupt and bit 1 enables the "transmit holding register empty" interrupt, so transmission and reception can also be done with interrupts ([4.10.17](/4.10.17#sec-17.4)).

On the QEMU `virt` platform and the experimental system of [4.10.19](/4.10.19), the serial registers start at `0x1000_0000`, the data register is at `0x1000_0000` and the line status register at `0x1000_0005`, with bit 5 meaning that transmission is possible and bit 0 that data have been received, exactly the layout of the 16550. The RISC-V assembly for initialization and polled transmission and reception follows (the serial controller of the experimental system has a fixed baud rate and needs no initialization):

```asm
    .equ UART, 0x10000000
    .equ RBR, 0                 # receive buffer (read)
    .equ THR, 0                 # transmit holding register (write)
    .equ LCR, 3
    .equ LSR, 5
    .equ FCR, 2

# 8N1 at f_clk / (16 * divisor); a0 = divisor
uart_init:
    li    t0, UART
    li    t1, 0x80
    sb    t1, LCR(t0)           # DLAB = 1: offsets 0 and 1 address the divisor latch
    sb    a0, 0(t0)             # DLL
    srli  t1, a0, 8
    sb    t1, 1(t0)             # DLM
    li    t1, 0x03
    sb    t1, LCR(t0)           # DLAB = 0, 8 data bits, no parity, 1 stop bit
    li    t1, 0x07
    sb    t1, FCR(t0)           # enable and clear both FIFOs
    ret

# send the byte in a0
uart_putc:
    li    t0, UART
1:  lbu   t1, LSR(t0)
    andi  t1, t1, 0x20          # THRE: may write the next byte?
    beqz  t1, 1b
    sb    a0, THR(t0)
    ret

# return the next received byte in a0
uart_getc:
    li    t0, UART
1:  lbu   t1, LSR(t0)
    andi  t1, t1, 0x01          # DR: a byte has arrived?
    beqz  t1, 1b
    lbu   a0, RBR(t0)
    ret
```

Note that the status register must be read first and then tested bit by bit; one cannot use whether the whole status byte is zero as the condition, because other bits (such as TEMT and the error flags) may also be 1.

### 18.2.6. Implementing a Serial Controller

When a serial controller is implemented on an **FPGA**, the transmitter is a **finite-state machine** plus a bit-time **counter** and a shift register. Sending a byte goes through IDLE → SEND_BEGIN (send the start bit) → SEND_DATA (the 8 data bits) → SEND_DONE (send the stop bit) → IDLE, each state lasting an integral number of bit times; no oversampling is used, but the system clock is counted directly (Example 18.2.1):

```systemverilog
module uart_tx #(
  parameter int CLK_FREQ = 50_000_000,
  parameter int BAUD     = 115_200
) (
  input  logic       clk, rst,
  input  logic       start,                 // one-cycle pulse: send `data`
  input  logic [7:0] data,
  output logic       busy,
  output logic       txd
);
  localparam int DIV = (CLK_FREQ + BAUD / 2) / BAUD;   // clock cycles per bit, rounded

  typedef enum logic [1:0] {IDLE, SEND_BEGIN, SEND_DATA, SEND_DONE} state_t;
  state_t state;
  logic [$clog2(DIV)-1:0] cnt;
  logic [2:0] idx;
  logic [7:0] shreg;
  logic       bit_end;

  assign busy    = (state != IDLE);
  assign bit_end = (cnt == DIV - 1);

  always_ff @(posedge clk) begin
    if (rst) begin
      state <= IDLE;
      txd   <= 1'b1;                          // the idle line is high
      cnt   <= '0;
      idx   <= '0;
    end else begin
      cnt <= (state == IDLE || bit_end) ? '0 : cnt + 1'b1;
      case (state)
        IDLE:       if (start) begin
                      shreg <= data;
                      txd   <= 1'b0;          // start bit
                      state <= SEND_BEGIN;
                    end
        SEND_BEGIN: if (bit_end) begin
                      txd   <= shreg[0];      // least significant bit first
                      shreg <= shreg >> 1;
                      idx   <= '0;
                      state <= SEND_DATA;
                    end
        SEND_DATA:  if (bit_end) begin
                      if (idx == 3'd7) begin
                        txd   <= 1'b1;        // stop bit
                        state <= SEND_DONE;
                      end else begin
                        txd   <= shreg[0];
                        shreg <= shreg >> 1;
                        idx   <= idx + 1'b1;
                      end
                    end
        SEND_DONE:  if (bit_end) state <= IDLE;
      endcase
    end
  end
endmodule
```

The receiver has the states IDLE → RECV_DATA → RECV_DONE. RxD comes from another chip and is unrelated to the local clock, so it must pass through a two-stage **synchronizer** ([4.9.9](/4.9.9#sec-9.10.1)) before use, otherwise **metastability** may occur; after a falling edge is detected, half a bit time is counted to confirm the start bit, then one bit is sampled every bit time and shifted into the shift register, and after 8 bits have been received the stop bit is checked and the "data received" flag is set.

Attaching the transceiver to a **Wishbone bus** ([4.10.16](/4.10.16#sec-16.7.3)) means adding a register interface around it:

- Write to the data address: if the transmitter is not busy, generate a `start` pulse to hand the byte to the transmitter;
- Read from the data address: return the received byte and clear the "data received" flag;
- Read from the status address: return a byte whose bit 5 is transmitter idle (`~busy`) and whose bit 0 is the "data received" flag.

Two details deserve attention. First, the Wishbone ACK only means that this register access is complete, not that the whole frame has been sent: sending a byte at 115200 Bd takes about $87\,\mu\mathrm{s}$, which is 4340 clock cycles at $50\,\mathrm{MHz}$ and far slower than a bus access, so software must poll the status before each write of data. Second, a 32-bit Wishbone bus is byte-addressed and distinguishes bytes with the byte select signal SEL: when `0x1000_0005` is accessed, the bus address is the containing word `0x1000_0004` with `SEL = 0010`, and the status byte appears on data lines `[15:8]`; the load path of the processor must shift it to the lowest byte according to the low two address bits and then extend it (`lbu` zero-extends, `lb` sign-extends).

### 18.2.7. Other Serial Interfaces

| Interface | Signals | Synchronization | Duplex | Typical use |
|---|---|---|---|---|
| RS-232 | TxD, RxD, ground, and handshake lines such as RTS/CTS | Asynchronous | Full duplex | Early terminals and modems; today industrial equipment and debug ports. Logic 1 is $-3$ to $-15\,\mathrm{V}$ and logic 0 is $+3$ to $+15\,\mathrm{V}$, so level-shifter chips are needed; the UART on a board usually uses 3.3 V logic levels directly and connects to a PC through a USB-to-serial chip |
| RS-485 | One differential pair | Asynchronous | Half duplex (two-wire) | Industrial field buses: multi-drop, differential signaling resists interference, distances over $1\,\mathrm{km}$ |
| SPI | SCLK, MOSI, MISO, one chip select per slave | Synchronous (the master supplies the clock) | Full duplex | Flash, ADCs, displays, and SD cards on a board; tens of MHz |
| I²C | SCL and SDA, two open-drain lines | Synchronous | Half duplex | Sensors, EEPROMs, and power-management chips on a board; 7-bit addresses, several devices share two wires, $100\,\mathrm{kb/s}$ to $1\,\mathrm{Mb/s}$ |

SPI and I²C are themselves simple synchronous serial buses: I²C distinguishes slaves by address and uses the wired-AND of open-drain outputs to implement **bus arbitration** among multiple masters; SPI selects the slave with a chip-select line, has no addressing or acknowledgment, and is the simplest and fastest.

## 18.3. USB

### 18.3.1. Design Goals and Topology

In the mid-1990s every kind of device on a PC had its own interface: keyboards and mice used PS/2, modems the serial port, printers the parallel port, joysticks the game port, and adding a device often meant opening the case to insert a card and setting jumpers. USB, introduced in 1996 by Intel, Microsoft, Compaq, and others, set out to unify them, with these design goals:

- The user need not set switches or jumpers on the card or device, or open the case to install a device;
- One kind of cable connects all devices, and devices can draw power from the cable;
- Up to 127 devices can be connected to one computer;
- Real-time devices (sound cards, telephones) are supported with guaranteed bandwidth;
- Devices can be connected and removed while the computer is running (hot plugging) without a reboot;
- Low cost.

**Definition 18.3.1 (Universal Serial Bus)** The serial peripheral bus standard in which a host controls the bus, several external devices are connected through hubs in a tiered-star topology, hot plugging and bus power are supported, and every transfer is initiated by the host, is called the **Universal Serial Bus** (USB).

```mermaid
flowchart TD
  HC["Host controller<br/>(host)"] --> RH["Root hub"]
  RH --> D1["Device: keyboard"]
  RH --> H1["Hub A"]
  RH --> H2["Hub B"]
  H1 --> D2["Device: mouse"]
  H1 --> D3["Device: flash drive"]
  H2 --> D4["Device: camera"]
  H2 --> H3["Hub C"]
  H3 --> D5["Device: printer"]
```

USB has a tiered-star topology: the host controller is attached to a root hub, and each downstream port of a hub can connect a device or a hub of the next tier; from the host to the farthest device there are at most 7 tiers (at most 5 hubs chained beyond the root hub). There is only one host on the bus and every transfer is initiated by the host according to its schedule, with devices only responding, so no **bus arbitration** is needed; this also means that a device cannot actively "interrupt" the host, and the so-called interrupt transfer is in fact the host polling the device at an agreed period (§18.3.3). Device addresses are 7 bits, and 0 is reserved for a device that has just been attached and has not yet been assigned an address, hence at most 127 devices.

### 18.3.2. Physical Layer and Versions

A USB 2.0 cable has 4 wires: power VBUS ($5\,\mathrm{V}$), ground, and a differential data pair D+ and D−. Data are sent half duplex over this pair without a separate clock: NRZI encoding is used (the level toggles for a 0 and stays for a 1), and a 0 is inserted after every six consecutive 1s (bit stuffing) so that the signal has enough transitions for the receiver to recover the clock; each packet begins with a SYNC field that lets the receiver lock onto the bit timing. USB 3.0 adds two differential pairs (SuperSpeed transmit and receive), allowing full-duplex transfer. The USB Type-C connector, released in 2014, has 24 pins, can be plugged in either way, and negotiates roles and power capability over the configuration channel CC.

| Version (year) | Speed name | Line rate | Notes |
|---|---|---|---|
| USB 1.1 (1998) | Low speed / full speed | $1.5$ / $12\,\mathrm{Mb/s}$ | Keyboards and mice use low speed |
| USB 2.0 (2000) | High speed | $480\,\mathrm{Mb/s}$ | Flash drives, cameras; still the most common USB |
| USB 3.0 / 3.2 Gen 1 (2008) | SuperSpeed | $5\,\mathrm{Gb/s}$ | 8b/10b encoding, about $500\,\mathrm{MB/s}$ effective |
| USB 3.2 Gen 2 (2013) | SuperSpeed+ | $10\,\mathrm{Gb/s}$ | 128b/132b encoding |
| USB 3.2 Gen 2×2 (2017) | | $20\,\mathrm{Gb/s}$ | Two lanes, Type-C only |
| USB4 (2019) | | $20$ / $40\,\mathrm{Gb/s}$ | Based on Thunderbolt 3; tunnels USB 3, DisplayPort, and **PCI Express** over the same link |
| USB4 v2.0 (2022) | | $80\,\mathrm{Gb/s}$ | PAM3 encoding; can be configured in an asymmetric mode of $120\,\mathrm{Gb/s}$ in one direction and $40\,\mathrm{Gb/s}$ in the other |

For power, a USB 2.0 port supplies $5\,\mathrm{V}$ at up to $500\,\mathrm{mA}$ ($2.5\,\mathrm{W}$); Type-C can supply $1.5$ or $3\,\mathrm{A}$ at $5\,\mathrm{V}$; the USB PD (Power Delivery) protocol lets the two sides negotiate higher voltages, up to $20\,\mathrm{V} \times 5\,\mathrm{A} = 100\,\mathrm{W}$ in PD 3.0, and PD 3.1 of 2021 extends the power range (EPR) with voltages up to $48\,\mathrm{V}$ and up to $240\,\mathrm{W}$, enough to power a laptop.

### 18.3.3. Transfer Types

A USB device consists of several endpoints; an endpoint is a source or sink of data on the device, identified by a 4-bit endpoint number, and endpoint 0 is the default control endpoint that every device must have. The logical channel between the host and an endpoint is called a pipe, and by transfer type there are four kinds:

| Transfer type | Characteristics | Typical devices |
|---|---|---|
| Control | Configures the device, sends commands, queries status; retransmits on error; supported by every device (endpoint 0) | Enumeration and configuration of all devices |
| Bulk | Large amounts of non-real-time data; retransmits on error; uses spare bus bandwidth with no latency guarantee | Flash drives, printers, scanners |
| Interrupt | Small amounts of data with a guaranteed maximum latency: the host polls at the interval declared by the endpoint (say every 1–10 ms); retransmits on error | Keyboards, mice, game controllers |
| Isochronous | Real-time data streams with bandwidth guaranteed per period; no retransmission, erroneous data are dropped | Sound cards, cameras |

The host controller allocates the time of each frame ($1\,\mathrm{ms}$ at full speed; high speed divides it further into 8 microframes of $125\,\mu\mathrm{s}$) among the pipes: isochronous and interrupt transfers reserve bandwidth in advance (at most 90% at full speed and 80% at high speed), and the rest goes to control and bulk transfers.

### 18.3.4. Packets, Transactions, and Frames

One data exchange on USB is called a transaction and generally consists of three packets: a token packet and a data packet from the host, and a handshake packet returned by the receiver. Each packet starts with an 8-bit packet identifier PID, made of a 4-bit type and the complement of those 4 bits, so that it checks itself:

| Packet type | PID | Contents |
|---|---|---|
| Token | OUT, IN, SETUP, SOF | 7-bit device address, 4-bit endpoint number, 5-bit CRC; the SOF packet holds an 11-bit frame number |
| Data | DATA0, DATA1 (high speed also has DATA2, MDATA) | Data payload (at most 64 bytes for full-speed bulk, 512 bytes for high-speed bulk, 1024 bytes for high-speed isochronous), 16-bit **CRC** |
| Handshake | ACK, NAK, STALL (high speed also has NYET) | PID only |
| Special | PRE, PING, etc. | |

- Every $1\,\mathrm{ms}$ (every $125\,\mu\mathrm{s}$ at high speed) the host sends an SOF (start of frame) packet that broadcasts the frame number to all devices, with which isochronous devices align their timing.
- Input transaction: the host sends an IN token packet (with address and endpoint number); the device replies with a data packet if it has data, with NAK if not, and with STALL if the endpoint is in error or halted; the host replies with ACK after receiving correct data.
- Output transaction: the host sends an OUT token packet followed immediately by a data packet; the device replies with ACK if it received the data correctly, and with NAK if it cannot accept them for now (the host retries later).
- DATA0 and DATA1 alternate and act as a sequence bit: if an ACK is lost, the sender retransmits the same data packet, and the receiver, seeing the same sequence bit as the previous one, knows it is a duplicate, acknowledges it, and discards it.

**Example 18.3.1** The line rate of full-speed USB is $12\,\mathrm{Mb/s}$, that is, $12\,000$ bits per frame and $1.5\,\mathrm{MB}$ per second. But every transaction has the overhead of SYNC, PID, address, CRC, end-of-packet, inter-packet gaps, and the handshake packet, and by the calculation of the specification at most 19 bulk transactions with a 64-byte payload fit in a frame, so the maximum throughput of bulk transfers is about $19 \times 64\,\mathrm{B} / 1\,\mathrm{ms} = 1.216\,\mathrm{MB/s}$, only 81% of the line rate; the smaller the payload, the larger the share of overhead. Likewise, high-speed bulk transfers have at most 13 transactions of 512 bytes per microframe, for a maximum of about $13 \times 512 \times 8000\,\mathrm{B/s} \approx 53\,\mathrm{MB/s}$ rather than $480/8 = 60\,\mathrm{MB/s}$.

:::

### 18.3.5. Enumeration

After a device is attached, the host recognizes and configures it through the following process, called enumeration:

1. The hub detects a device on the port (a full-speed device has a pull-up resistor on D+ and a low-speed device on D−, from which the host also learns its speed) and reports to the host;
2. The host resets the port and the device enters the default state, using address 0;
3. The host reads the device descriptor through a control transfer on endpoint 0 and learns the maximum packet size of endpoint 0;
4. The host assigns a unique address and tells the device with a SET_ADDRESS request;
5. The host reads the full device descriptor, the configuration descriptor, and the interface and endpoint descriptors (vendor ID, product ID, device class, the type and packet size of each endpoint, the current required, and so on, stored in the read-only memory of the device);
6. The host selects a configuration with SET_CONFIGURATION and the device starts to work; the **operating system** loads the appropriate **device driver** according to the vendor and product IDs or the device class (HID human interface device, mass storage, audio, video, …).

The standardization of device classes means that most devices need no vendor-specific driver: every USB keyboard works as an HID-class device and every flash drive as a mass-storage-class device.

## 18.4. Input Devices

### 18.4.1. Keyboards

A keyboard turns the position of the pressed key into a code sent to the host. With over a hundred keys, one wire per key is impractical, so the keys are arranged in an $n$-row by $m$-column matrix, each key sitting at the crossing of a row line and a column line and connecting the two when pressed; only $n + m$ wires are needed to identify $nm$ keys. The row-column scanning method is:

1. Output to rows $0, 1, \dots, n-1$ in turn a value in which only that row is 0 and all other rows are 1;
2. For each row output, read the values of the $m$ column lines (the column lines are pulled high through resistors);
3. If all values read are 1, no key in this row is pressed; if some bit is 0, the key at the crossing of that row and column is pressed;
4. Look up the key code from the row and column numbers.

**Example 18.4.1** An $8 \times 16$ matrix can identify 128 keys with 24 wires. Suppose scanning one row takes $5\,\mu\mathrm{s}$ (output the row value, wait for the levels to settle, read the column values), so scanning the whole keyboard takes $40\,\mu\mathrm{s}$; scanning once every $1\,\mathrm{ms}$ takes only 4% of the time of the keyboard's internal processor.

:::

Matrix scanning must also solve several problems:

- Bounce: mechanical contacts open and close repeatedly for a few milliseconds when pressed and released. *Debouncing* is needed: the state of a key is accepted only after it has stayed unchanged for several consecutive milliseconds, or a hardware circuit of an RC filter and a Schmitt trigger is used;
- Multiple keys and "ghost keys": when keys at three corners of a rectangle in the matrix are pressed at once, current detours through the third key and the key at the fourth corner appears to be pressed as well. Placing a diode in series with each key blocks the reverse current and allows any number of simultaneously pressed keys to be identified correctly (n-key rollover);
- Who scans: today every keyboard contains a microcontroller that scans, debounces, and encodes, and then sends the result to the host over a serial interface.

What a keyboard sends to the host is not characters but *scan codes* that represent key positions: a make code on press and a break code on release, translated into characters by the host driver according to the current keyboard layout and the state of modifier keys such as Shift. For example, in a PS/2 keyboard (scan code set 2) the make code of the A key is `0x1C` and the break code is `0xF0 0x1C`; a PS/2 keyboard interrupts the host once for every code it generates. A USB keyboard is an HID-class device and uses interrupt transfers, which the host polls every few milliseconds; the report under the boot protocol is 8 bytes: 1 byte of modifier-key bitmap, 1 reserved byte, and the usage codes of up to 6 keys currently pressed.

### 18.4.2. Mice

The mouse arose with the graphical user interface: Douglas Engelbart invented it in the 1960s while studying interactive computing for "augmenting human intellect", and the 1968 demonstration showed the mouse, hypertext, and windows publicly for the first time, for which he received the Turing Award in 1997. The function of the mouse is to convert movement on a desktop into movement of the cursor on the screen and to select objects and perform operations with buttons.

A mechanical mouse (obsolete) has a rubber ball inside, in contact with two mutually perpendicular rollers (the $x$ and $y$ directions); each roller drives a slotted encoder disk, with a light-emitting diode on one side and a phototransistor on the other. When the mouse moves, the ball turns the rollers and disks, the light is interrupted intermittently, and pulses are produced; each disk has two phototransistors a quarter period out of phase, producing a pair of quadrature square waves whose order of change gives the direction of rotation, while the number of pulses gives the distance moved.

An optical mouse illuminates the desktop with a **light-emitting diode** or a laser and uses a small **CMOS** image sensor to photograph the surface texture at thousands to over ten thousand frames per second (each frame only a few tens by a few tens of pixels); a built-in digital signal processor computes the **cross-correlation** of consecutive frames and finds the shift that makes them match best, which is the displacement of the mouse in that interval. The resolution of the sensor is given in counts per inch (CPI, often called DPI). The mouse reports the relative displacement $(\Delta x, \Delta y)$, the wheel, and the button states over USB or Bluetooth as an HID-class device.

### 18.4.3. Touchscreens

Phones and tablets use projected-capacitive touchscreens: on a transparent conductive layer (indium tin oxide) in front of the display, mutually perpendicular row and column electrodes are laid out, and each crossing forms a small **capacitance**. The controller drives the rows in turn and measures the charge induced on each column; when a finger approaches a crossing it diverts part of the field and reduces the mutual capacitance there. One scan gives a map of the capacitance change over the whole screen, from which the position of each touch is found, so multiple fingers can be recognized at once. The early resistive touchscreens made two conductive films touch under pressure and obtained coordinates by measuring the voltage division at the contact point; they are cheap but recognize only a single point and are mainly used in industrial equipment today.

## 18.5. Display Devices

### 18.5.1. Dot-Matrix Displays and the Framebuffer

Displays and printers are dot-matrix output devices: text and graphics are represented by combinations of dots, the output attributes (color, gray level) of each dot are stored, and the device outputs each dot according to its attributes. The main parameters are:

- Resolution: the number of pixels horizontally and vertically, such as $1920 \times 1080$ and $3840 \times 2160$ (4K);
- Color depth: the number of bits per pixel; 24-bit true color is 8 bits each for red, green, and blue ($2^{24} \approx 16.77$ million colors), and high-dynamic-range (HDR) displays use 10 bits per component;
- Refresh rate: the number of times per second the whole picture is redisplayed, commonly 60, 120, and 144 Hz.

Graphics and images differ in representation: graphics are described by lines and geometric elements (vectors), while images describe natural scenes and photographs with an array of pixels (bitmaps); both must be turned into pixels for display.

**Definition 18.5.1 (Framebuffer)** The memory area that holds all the pixel values of a whole screen image and from which the display controller repeatedly reads and sends to the display at the refresh rate is called the **framebuffer**, also called display memory.

The processor or GPU draws the content to be displayed into the framebuffer, while the display controller independently reads the framebuffer line by line at a fixed pace and sends it to the display, so the capacity and read bandwidth of the framebuffer are determined by resolution, color depth, and refresh rate. To avoid sending a picture that is half drawn (tearing), two framebuffers are usually used alternately: one is being displayed while the other is being drawn, and they are switched in the blanking interval between two frames (double buffering and vertical sync).

**Example 18.5.1** Compute the capacity of the framebuffer and the **bandwidth** needed for refresh:

- $1024 \times 768$, 24-bit color: one frame is $1024 \times 768 \times 3 = 2\,359\,296\,\mathrm{B} \approx 2.36\,\mathrm{MB}$ ($2.25\,\mathrm{MiB}$); refreshing 50 times per second needs $2.36 \times 50 \approx 118\,\mathrm{MB/s}$ ($112.5\,\mathrm{MiB/s}$). In the 1990s this already exceeded the capability of the ISA bus, so graphics cards had to carry their own display memory and attach to PCI or the dedicated AGP ([4.10.16](/4.10.16)).
- $3840 \times 2160$, 24-bit color, 60 Hz: one frame is $3840 \times 2160 \times 3 \approx 24.9\,\mathrm{MB}$ and the read bandwidth is $24.9 \times 60 \approx 1.49\,\mathrm{GB/s}$, the data rate of the display in the table of [4.10.17](/4.10.17#sec-17.1.1).
- $3840 \times 2160$, 10 bits per component (30-bit color), 144 Hz: the pixel data rate is $3840 \times 2160 \times 30 \times 144 \approx 35.8\,\mathrm{Gb/s}$, and with the blanking overhead added it is already close to the $48\,\mathrm{Gb/s}$ of HDMI 2.1, so such displays often need display stream compression (DSC).

:::

### 18.5.2. CRT

A cathode-ray tube (CRT) display (obsolete) consists of an electron gun, deflection coils, and a screen coated with phosphor: the electron beam emitted by the gun is steered by the deflecting magnetic field and strikes the phosphor, making it glow and produce a bright spot; a color CRT has three electron guns that hit red, green, and blue phosphors separately through a shadow mask. The phosphor afterglow lasts only a few milliseconds, so to obtain a steady image the whole screen must be scanned repeatedly, which is refresh, and the framebuffer was originally introduced for this purpose. There are two scanning methods: *raster scan* sweeps the beam from left to right and from top to bottom over the whole screen and controls the brightness of each point according to the framebuffer, and all dot-matrix displays today inherit this line-by-line timing (horizontal sync, vertical sync, blanking intervals); random scan moves the beam only along the lines to be displayed and was used in early vector graphics terminals.

### 18.5.3. LCD

A **liquid crystal** is a substance that combines the fluidity of a liquid with the optical anisotropy of a crystal; the arrangement of its molecules can be changed by an electric field, which changes the polarization direction of light passing through it.

**Definition 18.5.2 (Liquid-Crystal Display)** A flat-panel display that shows images by using an electric field to change the arrangement of the liquid crystal molecules in each pixel, thereby controlling the intensity of backlight transmitted through two polarizers, is called a **liquid-crystal display** (LCD).

Take the earliest twisted nematic (TN) type as an example: the liquid crystal layer is sandwiched between two polarizers whose polarization directions are perpendicular; with no voltage, the molecules are in a 90° twisted arrangement that rotates the polarization of incident light by 90°, light passes the second polarizer, and the pixel is bright; when a voltage is applied, the molecules align along the field, no longer rotate the polarization, and the light is blocked. The magnitude of the voltage determines the transmitted intensity, that is, the gray level; each pixel is divided into red, green, and blue subpixels, each with a color filter.

Modern LCDs are all active-matrix TFT-LCDs: each subpixel has a *thin-film transistor* (TFT) as a switch and a storage capacitor. The control circuit turns on the gates of one row of transistors at a time and writes the voltages of all subpixels in that row into the capacitors through the column lines, then turns them off, and the capacitors hold the voltage for one frame time. This is exactly the line-by-line timing of raster scanning. To remedy the narrow viewing angle of TN, IPS (in-plane switching, wide viewing angle and accurate color) and VA (vertical alignment, high contrast) liquid crystal modes appeared. An LCD does not emit light itself, and the backlight is provided by white LEDs; a mini-LED backlight divides the backlight into thousands of zones that can be dimmed independently and turns off the backlight in dark regions, greatly improving contrast.

### 18.5.4. OLED and Other Display Technologies

**Definition 18.5.3 (Organic Light-Emitting Diode)** A light-emitting diode whose emitting layer is a thin film of organic semiconductor and which emits light itself when current flows is called an **organic light-emitting diode** (OLED); a display that uses it as the pixel, with a thin-film transistor array controlling the current of each pixel, is called an OLED display.

Each OLED subpixel emits light itself, with no backlight or liquid crystal layer: black pixels emit no light at all, so contrast is extremely high; the response time is in microseconds; and the panel can be made very thin, even bendable and foldable. Its drawbacks are that the organic materials age (blue in particular), that displaying a static image for a long time leaves a ghost image (burn-in), and that the cost of large sizes is high. Almost all phones use OLED today, while LCD (including mini-LED backlight) and OLED coexist in TVs and monitors; MicroLED, which uses inorganic micro LEDs as pixels, is still under development. The plasma display panel (PDP) used a gas discharge in an inert gas to produce ultraviolet light that excites phosphors; it was used for large TVs but consumed much power and was discontinued around 2014.

### 18.5.5. Display Interfaces

The display controller sends the pixel stream to the display with the timing of raster scanning. The early VGA interface carried analog red, green, and blue signals and horizontal and vertical sync; today all interfaces are digital: HDMI (mainly for TVs and consumer electronics; $48\,\mathrm{Gb/s}$ for HDMI 2.1 and $96\,\mathrm{Gb/s}$ for HDMI 2.2, released in 2025) and DisplayPort (mainly for computers; the UHBR20 of DP 2.1 is $80\,\mathrm{Gb/s}$ over 4 lanes, carried as packets, and can be transported through the USB-C alternate mode or tunneled over USB4). Like PCIe, they use high-speed differential serial links.

## 18.6. Printers

A printer is also a dot-matrix output device. Dot-matrix impact printers (a column of pins striking a ribbon, today used only for multi-part forms) have been largely phased out; today the main types are laser printers and inkjet printers.

A laser printer uses electrostatic imaging, and its core is a photosensitive drum coated with a photoconductive material (selenium in early ones, hence the nickname "selenium drum"; organic photoconductors are mostly used today). The photoconductor is an insulator in the dark and becomes a conductor when illuminated. Printing a page proceeds as follows:

1. Charging: a charging roller gives the drum surface a uniform negative charge;
2. Exposure: a **laser** beam sweeps over the drum through a rotating polygon mirror and is switched on and off dot by dot according to the page's dot matrix; the illuminated dots discharge, forming an invisible electrostatic latent image on the drum;
3. Development: negatively charged toner is attracted to the discharged dots on the drum (the negative charge on the unexposed areas repels toner), turning the latent image into a toner image;
4. Transfer: the transfer roller behind the paper is positively charged and attracts the toner from the drum onto the paper;
5. Fusing: a heated roller and a pressure roller melt the toner and press it into the paper fibers to fix it;
6. Cleaning: residual toner is scraped off the drum and residual charge is erased by light, ready for the next turn.

So a laser printer outputs a whole page at a time, and the page must first be turned into a complete dot matrix inside the printer: the printer contains a processor and memory that execute the page description language sent by the host (PostScript, PCL) or an already rasterized image. An inkjet printer uses hundreds of tiny nozzles on the print head to spray ink drops directly onto the paper: the thermal type heats the ink instantly with a resistor to form a bubble that pushes out a drop, and the piezoelectric type pushes out a drop with the deformation of a piezoelectric crystal. Today's printers connect to the host over USB or a network and are slow devices, generally using interrupts or DMA to transfer data.

## Summary

- The interface sits between the bus and the device and performs device identification, control and status exchange, data buffering, format and level conversion, and support for interrupts and DMA (§18.1.2); the processor sees only a few port registers, and a programmable interface sets its mode of operation with control words (§18.1.3).
- Classification of serial communication:

  | Dimension | Categories |
  |---|---|
  | Direction | Simplex, half duplex, full duplex |
  | Timing | Synchronous (shared or embedded clock: SPI, I²C, USB, PCIe), asynchronous (start and stop bits: UART) |

- Start-stop frame: idle 1, start bit 0, 5–8 data bits (low bit first), an optional parity bit, 1–2 stop bits; 8N1 has an efficiency of 80%. The receiver realigns at every start bit and samples at the bit center; 8N1 tolerates a total baud rate error of about 4.6% (Example 18.2.2); baud rate $= f_{\mathrm{clk}} / (N \cdot D)$ (Example 18.2.1).
- The mode, command, and status words of the 8251A are typical of programmable interfaces (historical); today 16550-compatible UARTs are used: bit 5 (THRE) and bit 0 (DR) of LSR are used for polled transmission and reception, and the serial port of the experimental system and of QEMU `virt` is at `0x1000_0000` (§18.2.5); a serial controller consists of a state machine, a bit counter, and a shift register, and the Wishbone ACK does not mean that the whole frame has been sent (§18.2.6).
- USB: a host-controlled tiered-star topology, up to 127 devices, hot plugging, bus power (240 W with PD 3.1); versions from 12 Mb/s to 80 Gb/s for USB4 v2; four transfer types: control, bulk, interrupt (in fact polling), and isochronous; transaction = token packet + data packet + handshake packet, frame 1 ms, microframe 125 μs; enumeration assigns an address, reads descriptors, and loads a driver (§18.3).
- Input devices: matrix scanning, debouncing, diodes against ghost keys, and scan codes for keyboards; optical mice measure displacement by the cross-correlation of images; projected-capacitive touchscreens measure the change of mutual capacitance.
- Displays: framebuffer capacity $=$ resolution $\times$ color depth, bandwidth is that times the refresh rate (Example 18.5.1); CRTs are obsolete and left behind the timing of raster scanning; TFT-LCDs modulate a backlight with liquid crystal, OLEDs emit light themselves; the interfaces are HDMI and DisplayPort.
- Laser printer: charging, exposure, development, transfer, fusing, cleaning; toner sticks to the dots discharged by exposure.

## Questions

1. Send the ASCII character `K` (`0x4B`) in the 7E1 format (7 data bits, even parity, 1 stop bit) and draw the level sequence on TxD. At 9600 Bd, how many characters can be sent per second at most when sending continuously?

   **Answer** The low 7 bits of `0x4B` are `1001011`; from the least significant bit they are 1, 1, 0, 1, 0, 0, 1, which contain four 1s, so the even parity bit is 0. The level sequence (starting from idle) is: idle 1, start bit 0, data 1 1 0 1 0 0 1, parity 0, stop bit 1. Each frame has $1 + 7 + 1 + 1 = 10$ bits, so at most $9600 / 10 = 960$ characters per second.

2. A UART has an interface clock of $25\,\mathrm{MHz}$ and uses 16-times oversampling. What divisors give 9600 Bd and 115200 Bd, and what are the errors? Which one is usable?

   **Answer** $25 \times 10^6 / (16 \times 9600) = 162.76$; take 163, giving an actual $25 \times 10^6 / (16 \times 163) = 9585.9\,\mathrm{Bd}$, an error of $-0.15\%$. $25 \times 10^6 / (16 \times 115200) = 13.56$; take 14, giving an actual $111\,607\,\mathrm{Bd}$, an error of $-3.1\%$; take 13, giving an actual $120\,192\,\mathrm{Bd}$, an error of $+4.3\%$. By Example 18.2.2 the sum of the errors of the two sides must be below about 4.6%, and each side should generally stay within 2%, so 9600 Bd is usable, while the error of 115200 Bd is too large to be reliable; one can switch to 8-times oversampling ($25 \times 10^6/(8 \times 115200) = 27.13$, take 27, error $+0.47\%$) or change the clock.

3. Why does USB need no bus arbitration? A USB keyboard uses "interrupt transfer"; how does this differ from a device raising an interrupt request to the CPU in [4.10.17](/4.10.17)?

   **Answer** There is only one host on a USB bus, every transaction is initiated by the host, and a device responds only when asked, so devices never contend for the bus and no arbitration is needed. Interrupt transfer is not a request raised by the device: the host controller periodically polls the endpoint by sending an IN token at the interval declared by the endpoint (say $10\,\mathrm{ms}$), and the device replies NAK if it has no new data; what it guarantees is the "maximum waiting time". Only after the host controller has fetched the data does it notify the CPU through a PCIe interrupt (MSI), and that step is the interrupt in the sense of [4.10.17](/4.10.17).

4. For a $2560 \times 1440$, 24-bit color, 165 Hz display, how large must the framebuffer be at least? How much bandwidth does the display controller need to read it? With double buffering, how much display memory is needed?

   **Answer** One frame is $2560 \times 1440 \times 3 = 11\,059\,200\,\mathrm{B} \approx 11.06\,\mathrm{MB}$ (about $10.5\,\mathrm{MiB}$); the read bandwidth is $11.06\,\mathrm{MB} \times 165 \approx 1.82\,\mathrm{GB/s}$ (excluding blanking intervals, during which no data are read). Double buffering needs two framebuffers, about $22.1\,\mathrm{MB}$. In practice the framebuffer is often stored with 32 bits per pixel for alignment (the extra 8 bits hold alpha or padding), in which case one frame is about $14.7\,\mathrm{MB}$.

5. A $6 \times 8$ keyboard matrix has no diodes. Keys (1, 2), (1, 5), and (4, 2) (row, column) are pressed at the same time. What is read when row 4 is scanned? Why is the result misjudged? How can it be eliminated?

   **Answer** When row 4 is scanned, row 4 is 0 and the other rows are 1. Row 4 pulls column 2 low through key (4, 2); column 2 is connected to row 1 through key (1, 2), and row 1 pulls column 5 low through key (1, 5). So columns 2 and 5 both read 0, and the scanning program concludes that both (4, 2) and (4, 5) are pressed; (4, 5) is a "ghost key". Placing a diode in series with each key, allowing current only from the column line to the row line being pulled low, cuts the path that detours through (1, 2) and (1, 5); cheap keyboards instead detect such rectangular combinations in firmware and refuse to report the fourth key.
