---
title: "Secondary Storage: Disks, RAID, and Solid-State Drives"
description: Access methods and figures of merit of non-volatile storage; magnetic recording and the NRZ, FM, and MFM recording codes; hard disk structure, tracks, sectors, cylinders, and access-time calculation, SMR and HAMR; reliability, availability, MTTF, and failure rates of arrays; the layout, redundancy, and performance of RAID 0-6, the P+Q parity of RAID 6, and the rebuild problem; NAND flash cells, SLC to QLC, and 3D NAND, SSD organization, page-write/block-erase, the FTL, garbage collection, and wear leveling; SATA and NVMe; where HDDs and SSDs sit in the storage hierarchy.
source_hash: b04c379affcc
---

The registers, caches, and **main memory** of the preceding chapters are all volatile: their contents vanish when the power is switched off, and their price per byte is high. Programs and data that must be kept for a long time need secondary storage that is large, cheap, and non-volatile; it occupies the bottom level of the **memory hierarchy**. This chapter first covers the principle of magnetic surface storage and its recording codes, then the structure and access time of the hard disk. Starting from quantitative measures of reliability and availability, it then discusses how several disks can be combined into a faster and more reliable RAID. Finally it treats the solid-state drive built on NAND flash, whose physical properties (writes in units of pages, erases in units of blocks, a limited number of erase cycles) determine its entire internal design. How the **operating system** schedules disk requests, handles the small-write problem on a RAID, and uses TRIM is covered in [4.11.8](/4.11.8); this chapter concentrates on hardware structure, coding, and reliability calculations. Secondary storage is attached to the host through a **bus** and an interface; the details of SATA, PCIe, and related interfaces are in [4.10.16](/4.10.16), and data transfer methods such as DMA are in [4.10.17](/4.10.17).

## 15.1. Non-Volatile Storage and Magnetic Surface Storage

### 15.1.1. Volatile and Non-Volatile

| | Volatile memory | **Non-volatile memory** |
|---|---|---|
| Examples | SRAM (cache), DRAM (main memory) | Hard disks and magnetic tape (magnetic surface storage); optical discs; flash memory and SSDs |
| After power-off | Contents are lost | Contents are retained and can be stored offline |
| Speed | Fast (nanoseconds) | Slow (microseconds to milliseconds) |
| Access granularity | Bytes, cache blocks | Data blocks (sectors, pages; a few KiB) |
| Price per byte | High | Low |

Main memory holds the programs and data the CPU needs immediately; secondary storage (auxiliary memory) holds information that is not in use and brings it into main memory when needed. In **virtual memory**, secondary storage is the backing store of main memory: on a **page fault** the operating system loads a page from it ([4.10.14](/4.10.14)).

### 15.1.2. Access Methods

- **Random access**: any cell can be accessed directly by its address, the access time does not depend on where the information is stored, and every cell has its own read/write circuitry (SRAM, DRAM).
- Serial access: information is read and written bit by bit in sequence, the access time depends on the physical location of the information, and many storage bits share one read/write mechanism. There are two kinds:
  - Sequential access: one can only read from the beginning up to the desired position, as on magnetic tape;
  - Direct access: first position directly on a small region (one track of a disk), then wait inside the region for the desired data to rotate under the read/write head, as on a disk.

### 15.1.3. Figures of Merit

Magnetic surface storage records information on the surface of a carrier (disk platter, tape base) coated with magnetic material, and reads and writes it through the relative motion of the head and the medium. Its main figures of merit are:

- Recording density: the amount of binary information stored per unit length (tape) or per unit area (disk) of the magnetic layer. For disks it splits into track density (tracks per unit length in the radial direction) and bit density (bits per unit length along a track); their product is the areal density. The areal density of current high-capacity hard disks exceeds $1.5\,\mathrm{Gb\,mm^{-2}}$ (the industry habitually writes $1\,\mathrm{Tb}$ per square inch, with $1\,\mathrm{in} = 25.4\,\mathrm{mm}$).
- Storage capacity: the total amount of binary information that can be stored, in bytes.
- Average access time: the average time from issuing a read/write command until the head is positioned at the start of the data; for a disk it is the sum of the average seek time and the average rotational latency (Section 15.3.3).
- Data transfer rate: the amount of information read or written per unit time. When the head reads or writes a track continuously, the data transfer rate equals the bytes per track times the revolutions per second, which also equals the bit density times the linear speed of the track relative to the head.
- Error rate: the ratio of bits read incorrectly to the total bits read. The specified unrecoverable read error rate of hard disks (errors that remain after in-sector error correction) is $10^{-14}$ per bit (consumer) to $10^{-15}$ (enterprise); it is decisive for RAID rebuilds (Section 15.5.4).
- Price: price per byte (nowadays often per TB).

## 15.2. Magnetic Recording and Recording Codes

### 15.2.1. Principle of Magnetic Recording

The head is a coil wound on a soft magnetic material (high permeability, low coercivity, low remanence) with a very narrow gap. In writing, the current in the coil produces a magnetic field at the gap that magnetizes a small segment of the medium passing underneath; the direction of the current determines the direction of magnetization. The medium is a hard magnetic material (high coercivity, high remanence), so its magnetization remains after the field is removed and the information can be kept for a long time. In reading, the magnetized medium passes the read head. Early inductive heads induced a voltage pulse only where the magnetization reverses (a change of flux); the read head of a modern disk is a tunneling magnetoresistance (TMR) element whose resistance varies with the local magnetic field, but the read channel still detects the positions of the reversals.

What is actually recorded on the medium is therefore a sequence of magnetization reversals, and information must be encoded in the presence and position of reversals. In early disks the magnetization was parallel to the surface (longitudinal recording); from about 2005 it was changed to be perpendicular to the surface (perpendicular magnetic recording, PMR), which allows smaller magnetic domains and raised the areal density by more than an order of magnitude.

### 15.2.2. Recording Codes

**Definition 15.2.1 (Magnetic Recording Code)** A coding method that transforms a string of binary information, through the write circuit, into a sequence of magnetization reversals in the magnetic layer of the medium is called a **magnetic recording code**. A recording code is judged mainly by three criteria:

- **Coding efficiency**: the ratio of the bit density to the maximum reversal density, that is, how many bits each magnetization reversal can record. The number of reversals that can be written reliably per unit length of the medium is limited, so the higher the coding efficiency, the more bits the same medium can hold.
- **Self-clocking ability**: whether the synchronization clock can be extracted directly from the read signal so that the boundary of each bit is determined accurately. A code without self-clocking needs a separate synchronization signal, or loses the bit boundaries when a long run of identical bits occurs.
- **Read/write reliability**: resistance to interference and to positional offset.

Six classical recording codes are listed below ("reversal" means the write current changes direction):

| Code | Write 1 | Write 0 | Coding efficiency | Self-clocking |
|---|---|---|---|---|
| Return-to-zero (RZ) | Positive pulse | Negative pulse | 50% | Yes |
| Non-return-to-zero (NRZ) | Positive current | Negative current | 100% | No |
| Non-return-to-zero inverted on ones (NRZ1) | Reversal in the middle of the bit cell | No reversal | 100% | No |
| Phase modulation (PM) | Positive to negative in the middle of the bit cell | Negative to positive in the middle of the bit cell | 50% | Yes |
| Frequency modulation (FM) | Reversal at the start and in the middle of the bit cell | Reversal at the start of the bit cell only | 50% | Yes |
| Modified frequency modulation (MFM) | Reversal in the middle of the bit cell | No reversal, except a reversal at the start of the bit cell between two consecutive 0s | 100% | Yes |

In RZ the current returns to zero between two bits and every bit has a pulse, so it is self-clocking; but it cannot overwrite the existing magnetization directly, and the medium must be magnetized in one direction before writing. In NRZ the current reverses only when two adjacent bits differ, and NRZ1 reverses only at 1s. Both have at most one reversal per bit and are the most efficient, but a long run of 0s (for NRZ also a long run of 1s) contains no reversal at all, so the bit boundaries cannot be determined on reading. PM (that is, Manchester code, also used in early Ethernet) and FM reverse at least once per bit and are therefore self-clocking, at the price of two reversals per bit in the worst case, so the efficiency is only 50%. FM is the single-density code of floppy disks.

MFM is an improvement of FM: it removes most of the boundary reversals of FM and keeps only one between two consecutive 0s, which is enough to maintain synchronization. Any two reversals are then separated by at least one and at most two bit cells, so the minimum reversal spacing is twice that of FM; the same medium can be written at twice the bit density, which is why MFM is also called the "double-density" code (used in floppy disks and early hard disks).

**Example 15.2.1** Draw the write-current waveforms of the various recording codes for the bit sequence 101110001.

![Write-current waveforms of the bit sequence 101110001 under six recording codes. Dashed lines are bit-cell boundaries, and the number of reversals in the window is shown on the right: NRZ and NRZ1 have the fewest reversals but no reversals between long runs of identical bits; PM and FM reverse at least once per bit and are self-clocking; MFM reverses only in the middle of 1s and between consecutive 0s, obtaining self-clocking with a number of reversals close to NRZ1.](./plots/magnetic-recording.py)

For the 9 data bits in the figure, NRZ1 has 5 reversals (one per 1), MFM has 7 (5 for the 1s plus 2 between the three consecutive 0s), and PM and FM have 13 each.

:::

### 15.2.3. The Read/Write Channel of Modern Hard Disks

The recording codes above were used by historical floppy disks and early hard disks. As the bit density rises, adjacent reversals overlap in the read signal (intersymbol interference), and detecting pulse peaks one by one is no longer reliable. The read/write channel of a modern hard disk has three parts:

- Modulation code: a run-length limited (RLL) code requires the number of 0s between two reversals to lie between $d$ and $k$: $d$ limits the maximum reversal density, and $k$ guarantees reversals frequent enough to maintain synchronization. MFM is itself an RLL(1,3) code; later hard disks used RLL(2,7), and today's channels use modulation codes with looser constraints and higher efficiency.
- Partial-response maximum-likelihood (PRML) detection: instead of judging each pulse in isolation, the read signal is modeled as a known linear combination (the partial response) of several adjacent bits, and the Viterbi algorithm finds the most likely bit sequence (maximum likelihood). It became mainstream in the 1990s, and its present form is maximum-likelihood detection with noise prediction.
- Error-correcting code: every sector carries an error-correcting code. Early disks used Reed-Solomon codes; from about 2010 they switched to iteratively decoded LDPC codes, which together with a soft-decision detector approach the **channel capacity**. Sectors also grew from 512 B to 4 KiB (Advanced Format), since longer codewords correct more errors with a smaller relative overhead.

So what a present-day disk stores is a bit stream that has passed through modulation coding and error-correction coding, far from the FM/MFM of the floppy era, but the underlying problem, that information is recorded in reversals and the code must balance density against synchronization, is unchanged.

## 15.3. Hard Disks

### 15.3.1. Structure

**Definition 15.3.1 (Hard Disk Drive)** A secondary storage device that stores data by magnetic recording on the surfaces of rigid platters rotating at high speed, and is read and written by movable heads, is called a **hard disk drive** (HDD), also called a hard disk.

A hard disk consists of the following parts:

- Platters: aluminum-alloy or glass substrates coated with magnetic material on both sides. Several platters are stacked on a spindle and rotated by the spindle motor at a constant speed (mostly 5400 or 7200 rpm, revolutions per minute; high-speed 10000 and 15000 rpm enterprise disks have largely been replaced by SSDs).
- Heads: one per surface, mounted on a slider that "flies" on the air stream dragged along by the rotating surface, only a few nanometers above it. All heads are mounted on the same actuator arm assembly, driven by a voice-coil motor, and move together in the radial direction.
- Control electronics: the read/write channel, servo control, a **cache** (tens to hundreds of MiB), the interface controller, and the processor running the firmware.
- Sealed enclosure: the enclosure is sealed against dust. In high-capacity drives it is filled with helium: helium is only about one seventh as dense as air, so turbulence and drag are lower, the platters can be thinner and more numerous (a 3.5-inch drive can hold more than 10 platters), and power consumption is lower.

Compared with floppy disks, the platters of a hard disk are rigid and can be controlled precisely, so the density is higher, the rotation faster, and the transfer rate higher, and several platters can be combined.

### 15.3.2. Tracks, Sectors, and Cylinders

**Definition 15.3.2 (Track, Sector, and Cylinder)** The concentric circles on a surface centered on the spindle are called **tracks**; each track is divided into segments called **sectors**, and the sector is the smallest unit of reading and writing; the tracks of the same radius on all surfaces form a **cylinder**, and when the actuator does not move all heads are located on the same cylinder.

Besides the data (512 B, or 4096 B with "Advanced Format"), a sector contains a sector header (synchronization mark and address), an inter-sector gap, and the error-correcting code. A modern surface has hundreds of thousands of tracks (a track pitch of tens of nanometers).

- Zoned bit recording: in early hard disks every track had the same number of sectors, so the outer tracks, being longer, had a low bit density and wasted area. Modern drives keep the bit density roughly constant and divide the surface from inside to outside into zones, with more sectors per track in the outer zones. Since the rotation speed is constant, the data transfer rate at the outer edge is higher than at the inner edge (by a factor of about two), so the sequential read/write speed of a disk gradually falls from the beginning (outer edge) to the end (inner edge).
- Logical block address (LBA): early operating systems addressed by "cylinder-head-sector" triples; with zoned recording the geometry is no longer regular, so the drive presents only an array of sectors numbered from 0, which the firmware maps to physical locations, transparently remapping bad sectors to spare sectors. The drive keeps consecutive logical blocks physically consecutive, so sequential access is much faster than random access.

### 15.3.3. Access Time

Reading or writing a sector takes three steps: seek, in which the actuator moves the head to the target track (cylinder); rotational wait, until the target sector rotates under the head; and transfer, while the sector passes under the head. Adding the overhead of the disk controller processing the command gives the formula below; the **seek time** and **rotational latency** in it are defined in the operating system chapter ([4.11.8](/4.11.8)).

**Formula 15.3.1 (Disk Access Time)**

$$
T_{\mathrm{access}} = T_{\mathrm{seek}} + T_{\mathrm{rotation}} + T_{\mathrm{transfer}} + T_{\mathrm{controller}}.
$$
Here the average rotational latency is the time of half a revolution, $0.5/r$ ($r$ revolutions per second), and the transfer time is the amount of data divided by the data transfer rate.

The average seek time quoted by manufacturers is the average over all possible seek distances (about one third of the full stroke; about $4$-$9\,\mathrm{ms}$ for today's high-capacity drives). Because of the **locality of reference** of accesses and the scheduling of requests by the operating system, the actual average seek time is often only 25%-33% of the quoted value.

**Example 15.3.1** A disk has an average seek time of $12\,\mathrm{ms}$, a rotation speed of $5400\,\mathrm{rpm}$, a controller delay of $2\,\mathrm{ms}$, a data transfer rate of $5\,\mathrm{MB/s}$, and a sector size of $512\,\mathrm{B}$. Find the average time to read one sector and to read one page ($8\,\mathrm{KB}$, stored in 16 consecutive sectors).

One revolution takes $60/5400\,\mathrm{s} = 11.1\,\mathrm{ms}$, so the average rotational latency is half a revolution, $5.6\,\mathrm{ms}$. Reading one sector:

$$
12 + 5.6 + \frac{0.5\,\mathrm{KB}}{5\,\mathrm{MB/s}} + 2 = 12 + 5.6 + 0.1 + 2 = 19.7\,\mathrm{ms}.
$$
Reading a page needs only one seek and one rotational wait:

$$
12 + 5.6 + \frac{8\,\mathrm{KB}}{5\,\mathrm{MB/s}} + 2 = 12 + 5.6 + 1.6 + 2 = 21.2\,\mathrm{ms}.
$$
If these 16 sectors were scattered over the disk, each would need its own seek and wait, for a total of $16 \times 19.7 \approx 315\,\mathrm{ms}$, 15 times as long as when they are stored contiguously.

:::

In this example the transfer itself accounts for only 0.5% of the time to read one sector; the rest is mechanical positioning and fixed controller overhead. Two conclusions follow: the fixed overhead is a large fraction of the total time, so one transfer of a large amount of data is more efficient than several transfers of small amounts; and storing a page (a file) in adjacent sectors avoids extra seeks and rotational waits. With today's parameters ($7200\,\mathrm{rpm}$, $8\,\mathrm{ms}$ seek, $250\,\mathrm{MB/s}$), the **throughput** of random 4 KiB reads is only about $0.34\,\mathrm{MB/s}$, one seven-hundredth of sequential reads; see the random-versus-sequential example in [4.11.8](/4.11.8#sec-8.2.1) for the calculation.

Since a page is much larger than a sector, why not make sectors larger? First, availability: when a sector is physically damaged, only that one small sector needs to be taken out of service. Second, the error-correcting code is spread over each sector, and small sectors make error detection and correction fast. Third, flexibility: different operating systems can use different page sizes. As areal density rose, a single defect covered more bits, and sectors were eventually enlarged from 512 B to 4 KiB to hold a stronger error-correcting code.

A disk access caused by a page fault ties the earlier chapters together. The CPU issues a **virtual address**, the **translation lookaside buffer** misses, the **page table** shows that the page is not in main memory, and a **page fault** exception transfers control to the operating system. The operating system chooses a page to evict and, if it is dirty, writes it back first; it then sends a read command to the disk controller (over the bus). The disk seeks, waits for the sector, reads and verifies the data, and transfers the whole page into main memory by DMA over the bus. When the transfer ends the disk raises an **interrupt**, the operating system updates the page table, and the suspended process re-executes the memory instruction. The whole process takes milliseconds, during which the operating system switches to run another process.

### 15.3.4. Current Technology

Increases in areal density are limited by the "magnetic recording trilemma": the smaller a magnetic domain, the more easily thermal agitation flips it spontaneously (the superparamagnetic effect), which requires a medium of higher coercivity; but a high-coercivity medium needs a stronger write field, while the head is shrinking. Several recent technologies work around this limit:

**Definition 15.3.3 (Shingled and Heat-Assisted Magnetic Recording)** The write head is wider than the read head. **Shingled magnetic recording** (SMR) lets adjacent tracks partially overlap like roof shingles: writing the next track overwrites part of the previous one and leaves only the width needed by the read head, which raises the track density. **Heat-assisted magnetic recording** (HAMR) uses a laser on the head during writing to heat a small spot of the medium to several hundred degrees Celsius in about 1 ns, temporarily lowering the coercivity of a high-coercivity medium (such as FePt); after the write the spot cools quickly and the magnetization state is stably retained.

The price of SMR is that a track cannot be rewritten in place (this would destroy the overlapping tracks behind it); data can only be written sequentially within a "zone", and random writes must be buffered and reordered by the firmware (drive-managed) or written in zone order by the host (host-managed, similar to ZNS on SSDs). Conventional non-overlapping tracks are called CMR. HAMR drives began volume shipments in 2024, with capacities above 30 TB per drive; another route is microwave-assisted writing (MAMR). To improve random-access capability, some high-capacity hard disks also put two independent actuator arms on the same spindle (dual actuators), which doubles the IOPS per TB.

The capacity of hard disks is still growing, but the mechanical times of seek and rotation have improved only a few times over several decades, and the random IOPS per TB keeps falling. Today's hard disks are therefore used mainly for high-capacity storage with mostly sequential access (object storage, backup, data lakes), and latency-sensitive workloads are left to SSDs.

## 15.4. Reliability and Availability

### 15.4.1. Definitions

A storage system must first of all "not forget". Suppose the service of a system has two states: delivering service as specified (service accomplishment), and deviating from the specification (service interruption). The transition from the former to the latter is a failure, and the return from the latter to the former is a restoration.

**Definition 15.4.1 (Reliability and Availability)** Reliability is the ability to provide service continuously from a given reference time, measured by the **mean time to failure** (MTTF), that is, how long on average the system runs without failing; the length of a service interruption is measured by the **mean time to repair** (MTTR). **Availability** is the fraction of time the system spends in the service-accomplishment state as it alternates between service accomplishment and service interruption:

$$
A = \frac{\mathrm{MTTF}}{\mathrm{MTTF} + \mathrm{MTTR}}. \tag{15.1}
$$
$\mathrm{MTBF} = \mathrm{MTTF} + \mathrm{MTTR}$ is called the mean time between failures.

The two are often confused: reliability concerns how often a device breaks, availability concerns what fraction of the time the system works normally. Eq. (15.1) shows that shortening the repair time and lengthening the time to failure are equally effective for availability; availability is often expressed in "nines", and 99.99% corresponds to about 53 minutes of downtime per year; for its use in software systems see [4.14.5](/4.14.5).

Availability can be raised by redundancy: adding check codes and spare components lets the system keep serving when a component fails. Reliability must instead be raised by improving the operating environment, improving the reliability of each component, and reducing the number of components. The two do not always move together: adding redundant components raises availability, but with more components the frequency of "some component fails" actually increases (Section 15.4.3). There are three ways to raise the MTTF: fault avoidance (preventing faults by design and manufacturing), fault tolerance (using redundancy so that the system still meets its specification when a component fails), and fault forecasting (detecting and replacing a component before it fails, such as the SMART self-monitoring data of hard disks).

### 15.4.2. Annual Failure Rate

A large MTTF is not intuitive, so it is often converted into an annual failure rate.

**Definition 15.4.2 (Annual Failure Rate)** The fraction of a population of devices expected to fail within one year is called the **annual failure rate** (AFR). When device lifetimes follow an **exponential distribution** (the failure rate $\lambda = 1/\mathrm{MTTF}$ does not change with time),

$$
\mathrm{AFR} = 1 - \mathrm{e}^{-8760\,\mathrm{h}/\mathrm{MTTF}} \approx \frac{8760\,\mathrm{h}}{\mathrm{MTTF}},
$$
where the approximation holds when the AFR is small (one year $= 365 \times 24 = 8760\,\mathrm{h}$).

**Example 15.4.1** A hard disk has a quoted MTTF of $1\,000\,000\,\mathrm{h}$, which seems to mean it takes 114 years to fail. A data center has 50 000 servers with two disks each; how many disks are expected to fail per year?

$\mathrm{AFR} \approx 8760/1\,000\,000 = 0.876\%$, so about 876 of the 100 000 disks fail each year, more than two per day on average.

:::

Large-scale measurements show that the actual annual failure rate of hard disks is usually higher than the quoted value, commonly 1%-4%, and that the failure rate varies with the age of the disk (early failures and wear-out) rather than being constant.

### 15.4.3. Reliability of Arrays

Let $N$ independent disks form a system in which the failure of any one counts as a system failure (no redundancy). If the lifetime of each disk is exponentially distributed with failure rate $\lambda$, the time to the first failure is the minimum of $N$ independent exponential random variables, which is exponentially distributed with failure rate $N\lambda$, so

$$
\mathrm{MTTF}_{\text{array}} = \frac{\mathrm{MTTF}_{\text{disk}}}{N}.
$$
In an array of 100 disks with MTTF $10^6\,\mathrm{h}$, one disk fails on average every $10^4\,\mathrm{h}$ (about 14 months). Replacing one large disk with many small ones can improve performance, but the reliability falls in proportion to the number of disks, which is exactly why a RAID must add redundancy.

![Left: probability that an array of N independent disks loses at least one disk within a year, 1 - exp(-8760N/MTTF), with curves for an MTTF of 1 million and 2.5 million hours. Right: for a RAID 5 of 8 disks rebuilding after one disk fails, the probability of reading all the other 7 disks without an unrecoverable read error falls with the capacity of a single disk, with curves for error rates of 1e-14 and 1e-15 per bit.](./plots/array-reliability.py)

## 15.5. RAID

### 15.5.1. Idea

CPU performance once doubled about every 18 months, while the disk seek time fell only from 50-100 ms in the 1970s to a few milliseconds today, and the gap keeps widening. Processors use parallelism to raise performance, and storage can do the same: distribute data over several disks and access them in parallel. In 1988 Patterson, Gibson, and Katz proposed the **redundant array of independent disks**, or RAID: $N$ low-cost disks form a uniformly managed array in place of one expensive large disk, with the goals of obtaining the capacity of $N$ disks, shorter access times, and a better price/performance ratio, and of using redundancy to raise availability. In the original paper the "I" stood for "inexpensive"; industry later renamed it "independent".

RAID uses three techniques:

- Striping: the logical disk is divided into strips (each of several sectors, for example 64 KiB) that are written to the disks in turn in round-robin fashion; the strips at the same position on all disks form a stripe. A large request uses all disks at once, and independent small requests can be served by different disks in parallel, all transparently to software.
- Mirroring: the same data is kept on two (or more) disks.
- Parity: each stripe stores a parity strip obtained as the bitwise **exclusive or** of its data strips, so that when any one disk is lost it can be recomputed from the others.

Why can a single **parity code** bit "correct" the data of an entire disk? Because a disk failure is detectable: the disk is dead, or the sector's error-correcting code reports that it cannot be read, so the controller knows which disk is lost. A loss at a known position is called an erasure. By the theory of **Hamming distance** in [4.10.4](/4.10.4#sec-4.4.1), a code with distance $d$ can correct $d-1$ erasures, while a **parity code** with distance 2 can only detect one error at an unknown position. A RAID is essentially an **erasure code** ([4.10.4](/4.10.4#sec-4.4.5)) applied at the level of disks.

### 15.5.2. RAID 0-6

Below, D denotes a data strip, P and Q denote parity strips, and each column is one disk.

RAID 0 (striping, no redundancy):

| Disk 0 | Disk 1 | Disk 2 | Disk 3 |
|---|---|---|---|
| D0 | D1 | D2 | D3 |
| D4 | D5 | D6 | D7 |
| D8 | D9 | D10 | D11 |

When software reads four consecutive strips starting at a strip boundary, the controller splits the request into four read commands executed in parallel. Capacity and bandwidth are $N$ times those of one disk, which suits requests for large amounts of data; but there is no redundancy at all, the loss of any one disk loses data, and the MTTF is only $1/N$ of a single disk, so strictly speaking this is not a "redundant" array.

RAID 1 (mirroring): every disk has an identical backup disk.

| Disk 0 | Disk 1 | Disk 2 | Disk 3 | Disk 0′ | Disk 1′ | Disk 2′ | Disk 3′ |
|---|---|---|---|---|---|---|---|
| D0 | D1 | D2 | D3 | D0 | D1 | D2 | D3 |
| D4 | D5 | D6 | D7 | D4 | D5 | D6 | D7 |

Every write must be done twice, so write performance is the same as without mirroring; reads can be served from either copy, the load is spread over two disks, and read performance doubles. The redundancy overhead is 100%, the highest cost; when a disk fails, one only needs to insert a new disk and copy from the mirror, which is simple. Mirroring combined with striping is RAID 10 (mirror first, then stripe).

RAID 2 (bit interleaving, Hamming code): data is distributed in units of bits (or words). For example, each nibble (4 bits) is extended with 3 **Hamming code** check bits to form a 7-bit codeword (bits 1, 2, and 4 are the check bits, [4.10.4](/4.10.4#sec-4.4.3)), and 7 disks store one bit each. The spindles of the disks must rotate in synchrony, the number of disks is large, and the redundancy overhead is high (here 3/7).

RAID 3 (bit interleaving, single parity disk): a simplification of RAID 2 in which only one parity bit is computed per word and written on one parity disk.

| Disk 0 | Disk 1 | Disk 2 | Disk 3 | Parity disk |
|---|---|---|---|---|
| Bit 0 | Bit 1 | Bit 2 | Bit 3 | P |

Since a disk failure is an erasure, a single parity bit is enough to recover a whole disk, which shows that the Hamming code of RAID 2 is superfluous (the error-correcting code inside each disk sector already takes care of detecting errors). The disks must still be strictly synchronized, every access uses all disks, and the array can serve only one request at a time, so it suits only large sequential transfers.

RAID 4 (block interleaving, dedicated parity disk): strips are striped as in RAID 0, with one more disk holding the parity strip of each stripe:

| Disk 0 | Disk 1 | Disk 2 | Disk 3 | Disk 4 |
|---|---|---|---|---|
| D0 | D1 | D2 | D3 | P0-3 |
| D4 | D5 | D6 | D7 | P4-7 |
| D8 | D9 | D10 | D11 | P8-11 |

Parity need not be computed over words, the disks need not be synchronized, and a small read touches only one disk. But every write must update the parity strip: a small write that changes a single strip must read the old data and the old parity, compute $P_{\mathrm{new}} = P_{\mathrm{old}} \oplus D_{\mathrm{old}} \oplus D_{\mathrm{new}}$, and write both back, four I/Os in total; this is the **small-write problem** of [4.11.8](/4.11.8). All writes access the same parity disk, whose heavy load becomes the bottleneck.

RAID 5 (block interleaving, distributed parity): the parity strips are distributed evenly over all disks in rotation:

| Disk 0 | Disk 1 | Disk 2 | Disk 3 | Disk 4 |
|---|---|---|---|---|
| D0 | D1 | D2 | D3 | P0-3 |
| D4 | D5 | D6 | P4-7 | D7 |
| D8 | D9 | P8-11 | D10 | D11 |
| D12 | P12-15 | D13 | D14 | D15 |
| P16-19 | D16 | D17 | D18 | D19 |

Small writes to different stripes fall on different disks and can proceed in parallel, so the parity-disk bottleneck disappears; read requests can also use all $N$ disks. The redundancy overhead is only $1/N$, and RAID 5 was therefore the most commonly used level for a long time. Its weakness is the rebuild after a disk failure: the contents of all the other disks must be read in full to recompute the failed disk, which is complicated and slow, and no redundancy is left during the rebuild (Section 15.5.4).

RAID 6 (double distributed parity): every stripe has two independent parity strips P and Q, also distributed in rotation, and any two disks can fail at the same time without data loss:

| Disk 0 | Disk 1 | Disk 2 | Disk 3 | Disk 4 | Disk 5 |
|---|---|---|---|---|---|
| D0 | D1 | D2 | D3 | P | Q |
| D4 | D5 | D6 | P | Q | D7 |
| D8 | D9 | P | Q | D10 | D11 |

### 15.5.3. The P+Q Parity of RAID 6

The two parities cannot both be exclusive ORs: when two disks are lost at once, one XOR equation cannot solve for two unknown blocks. The usual approach takes an XOR for P and a Reed-Solomon code for Q, computed byte by byte in the **finite field** $\mathrm{GF}(2^8)$ ([4.10.4](/4.10.4#sec-4.4.5)). Let the data blocks be $D_0, \dots, D_{n-1}$ and let $g$ be a generator of $\mathrm{GF}(2^8)$,

$$
P = D_0 \oplus D_1 \oplus \cdots \oplus D_{n-1}, \qquad Q = g^0 D_0 \oplus g^1 D_1 \oplus \cdots \oplus g^{n-1} D_{n-1},
$$
where multiplication is multiplication in $\mathrm{GF}(2^8)$ and addition is simply XOR.

- Loss of one data block: recover it from P as in RAID 5.
- Loss of one data block and P: recover the data block from Q, then recompute P.
- Loss of two data blocks $D_x, D_y$ ($x \ne y$): compute $P' = D_x \oplus D_y$ and $Q' = g^x D_x \oplus g^y D_y$ from the surviving blocks. Multiplying $P'$ by $g^y$ and adding to $Q'$ cancels the term of $D_y$:

  $$
  D_x = \frac{Q' \oplus g^y P'}{g^x \oplus g^y}, \qquad D_y = P' \oplus D_x .
  $$
  Since $g$ is a generator and $x \ne y < 255$, we have $g^x \ne g^y$, so the denominator is nonzero.

The software RAID 6 of Linux uses this P+Q scheme ($g = 2$, field polynomial $x^8 + x^4 + x^3 + x^2 + 1$). Another family of schemes uses only XOR and organizes the parity in two dimensions: besides the "row" parity there is a second set of parities along "diagonals" (such as EVENODD and row-diagonal parity, RDP), which also tolerates the failure of any two disks. A small write on RAID 6 must update two parities and takes six I/Os.

### 15.5.4. Comparison of Levels and the Rebuild Problem

| Level | Minimum disks | Usable capacity | Failed disks tolerated | I/Os per small write | Status |
|---|---|---|---|---|---|
| RAID 0 | 2 | $N$ | 0 | 1 | Scratch data, performance-critical uses |
| RAID 1 / 10 | 2 / 4 | $N/2$ | 1 (RAID 10: one per mirrored pair) | 2 | Common |
| RAID 2 | - | about $N/2$ | 1 | - | No longer used |
| RAID 3 | 3 | $N-1$ | 1 | - | Rarely used |
| RAID 4 | 3 | $N-1$ | 1 | 4 (parity disk is the bottleneck) | Rarely used |
| RAID 5 | 3 | $N-1$ | 1 | 4 | Common, suited to smaller disks |
| RAID 6 | 4 | $N-2$ | 2 | 6 | Mainstream for large disks |

(Capacity is in units of one disk; in RAID 10, data is lost only if a second disk fails within the same mirrored pair.)

An array with redundancy loses data only when "one disk fails and another fails before the repair is complete". For RAID 5, the rate of the first failure is $N/\mathrm{MTTF}$; within a repair window of length MTTR, the probability that one of the other $N-1$ disks fails is about $(N-1)\,\mathrm{MTTR}/\mathrm{MTTF}$. The mean time to data loss is therefore about

$$
\mathrm{MTTDL}_{\text{RAID 5}} \approx \frac{\mathrm{MTTF}^2}{N(N-1)\,\mathrm{MTTR}}, \qquad \mathrm{MTTDL}_{\text{RAID 6}} \approx \frac{\mathrm{MTTF}^3}{N(N-1)(N-2)\,\mathrm{MTTR}^2}.
$$

**Example 15.5.1** Eight disks with an MTTF of $1.2 \times 10^6\,\mathrm{h}$ form a RAID 5, and rebuilding a disk takes 24 h. By the formula above,

$$
\mathrm{MTTDL} \approx \frac{(1.2 \times 10^6)^2}{8 \times 7 \times 24}\,\mathrm{h} = \frac{1.44 \times 10^{12}}{1344}\,\mathrm{h} \approx 1.1 \times 10^9\,\mathrm{h},
$$
about 120 000 years, which looks safe enough.

:::

This estimate is badly over-optimistic, for three reasons:

- Failures are not independent: disks from the same batch, the temperature and vibration of the same enclosure, and the same power outage make disks tend to fail together; the rebuild itself also subjects the surviving disks to sustained full-load reading.
- Rebuild time grows with capacity: disk capacity has grown far faster than bandwidth, and a 20 TB disk takes about 22 hours to rebuild even at a full $250\,\mathrm{MB/s}$, longer when the array must also serve users.
- Unrecoverable read errors (UREs): a rebuild must read all the other disks completely. Reading 7 disks of 20 TB is $1.12 \times 10^{15}$ bits; at the enterprise error rate of $10^{-15}$ per bit one expects 1.12 unreadable sectors, so the probability of completing the rebuild without error is only about 33% (see the RAID-level selection example in [4.11.8](/4.11.8#sec-8.4.2) for the calculation). For RAID 5, a URE during the rebuild means the data of that stripe is lost.

The larger the disks, therefore, the less desirable RAID 5 becomes: arrays of large disks mainly use RAID 6, triple replication, or more general erasure codes. Distributed storage in data centers applies erasure codes across servers; for example, data is cut into 10 blocks and 4 Reed-Solomon parity blocks are added and spread out, so that any 4 lost blocks can be recovered, with a redundancy overhead of 40%, much smaller than the 200% of triple replication. For how RAID is implemented in the operating system, stripe alignment, and related issues, see [4.11.8](/4.11.8).

## 15.6. Solid-State Drives

### 15.6.1. Flash Cells

**Definition 15.6.1 (Solid-State Drive)** A secondary storage device that uses an array of flash chips as the storage medium, has no moving mechanical parts, and presents to the host the same block-device interface as a hard disk is called a **solid-state drive** (SSD), also called a solid-state disk.

An SSD has no moving parts, so it is quiet, low in power consumption, shock-resistant, low in heat output, and fast in random access; the price is a higher cost per TB than a hard disk, and the fact that each storage cell can withstand only a limited number of erase/write cycles.

**Flash memory** is a kind of electrically erasable read-only memory (EEPROM). Its storage cell is a special MOS field-effect transistor.

**Definition 15.6.2 (Floating-Gate Transistor)** A device that stores information by inserting between the control gate and the channel of a MOSFET a conductive layer completely surrounded by insulating oxide (the **floating gate**), and using the charge stored in the floating gate to change the threshold voltage of the transistor, is called a **floating-gate transistor**. A device in which the floating gate is replaced by charge traps in an insulating material such as silicon nitride, with the charge bound in the traps, is called a charge-trap cell.

- Programming (writing): a high voltage on the control gate makes electrons tunnel from the channel into the floating gate; the more electrons in the floating gate, the higher the threshold voltage. A cell whose threshold voltage exceeds the reference value reads as 0.
- Erasing: a high voltage on the substrate pulls the electrons out of the floating gate, the threshold voltage drops, and the cell reads as 1. Erasing can only be done on a whole block of cells at once.
- Reading: a read voltage between the two thresholds is applied to the control gate, and one checks whether the transistor conducts.

The floating gate is surrounded by insulation and the electrons cannot escape, so the information can be kept for years without power. But each programming and erasure damages the oxide through tunneling in a high electric field and accumulates trapped charge; after many cycles a cell can no longer hold its state reliably. Two measures describe this: endurance (the number of program/erase cycles, P/E cycles, a cell can withstand) and retention (how long written data can be kept, which degrades with wear).

### 15.6.2. Multi-Level Cells and 3D NAND

**Definition 15.6.3 (Multi-Level Cell)** A flash cell that divides the threshold-voltage range of the cell into $2^n$ intervals and stores $n$ bits per cell is called SLC, MLC, TLC, QLC, and PLC for $n = 1, 2, 3, 4, 5$ respectively; cells with $n \ge 2$ are collectively called **multi-level cells**.

| Type | Bits per cell | Threshold levels | Typical endurance (P/E cycles) | Use |
|---|---|---|---|---|
| SLC | 1 | 2 | about $10^5$ | Industrial grade; also the write cache inside TLC/QLC drives (pseudo-SLC) |
| MLC | 2 | 4 | about $3\times 10^3$-$10^4$ | Early enterprise drives, now rare |
| TLC | 3 | 8 | about $10^3$-$3\times 10^3$ | Mainstream today |
| QLC | 4 | 16 | about $10^3$ | High-capacity, read-mostly drives, now widespread |
| PLC | 5 | 32 | lower | Research and sample stage |

The more bits per cell, the smaller the spacing between adjacent levels, so programming must inject charge in finer steps and writes are slower; reading is more sensitive to small losses of charge, so endurance and retention are worse and a stronger error-correcting code is needed (LDPC codes are in general use today). Adjacent levels are assigned bit values by a **Gray code**, so that a threshold shift to an adjacent level causes only a one-bit error, which makes error correction easier.

NAND flash connects dozens of cells in series into a string (the shape of the pull-down network of a **NAND** gate, hence the name), which saves the contact hole of each cell and gives a much higher density than NOR flash, in which cells are connected in parallel (NOR can be read randomly by byte and is used to hold code); all secondary storage therefore uses NAND. Once planar cells shrank to a dozen or so nanometers, interference between adjacent floating gates and the number of electrons a cell can hold (only a few dozen) became the bottleneck. 3D NAND stands the strings upright: hundreds of alternating layers of gate and insulator are deposited, and vertical channel holes are then etched through all layers, each hole being a string of charge-trap cells. Density is raised by adding layers rather than by shrinking linewidth, and chips in volume production in 2025 exceed 300 layers.

### 15.6.3. From Chip to SSD

An SSD consists of the SSD controller (a multicore embedded processor plus dedicated error-correction and encryption hardware), the flash array, optional on-board DRAM (mainly to hold the mapping table), and the interface to the host (SATA, SAS, or PCIe). The flash array is organized hierarchically:

```mermaid
flowchart TD
  C["SSD controller"] --> CH0["Channel 0"]
  C --> CH1["Channel 1"]
  C --> CHn["... (usually 8-16 channels)"]
  CH0 --> P0["Package (chip)"]
  CH0 --> P1["Package"]
  P0 --> D0["Die (executes commands independently)"]
  P0 --> D1["Die"]
  D0 --> PL0["Plane (can operate in parallel)"]
  D0 --> PL1["Plane"]
  PL0 --> B["Block: smallest unit of erasure, hundreds to thousands of pages, several MiB to tens of MiB"]
  B --> PG["Page: smallest unit of read/write, 4-16 KiB"]
```

A channel connects several packages, a package has 1-16 dies, and each die has 2-6 planes. The unit of reading and writing is the page and the unit of erasing is the block; the latencies of the three operations differ greatly:

| Operation | Unit | Typical latency (TLC) |
|---|---|---|
| Read | Page | Tens of microseconds |
| Write (program) | Page | Hundreds of microseconds |
| Erase | Block | Several milliseconds |

A single die is not fast; the high bandwidth of an SSD comes from parallelism: the controller spreads consecutive data over different channels, dies, and planes and operates on them simultaneously.

Unlike a hard disk, a flash page cannot be rewritten in place: a page that has been written can be written again only after its block has been erased, and a block usually still holds other valid data. Therefore a write does not go back to the original page but to a new free page (in the same block, or in a different block, plane, or even die), and the original page is marked invalid. A mapping table is thus needed between the logical address seen by the host and the physical page where the data actually resides, and this work is done by the **flash translation layer** in the firmware ([4.11.8](/4.11.8#sec-8.3.2)). The three tasks of the FTL are address mapping, garbage collection, and wear leveling.

### 15.6.4. Garbage Collection

After repeated out-of-place writes, the free pages run out and the drive is littered with invalid pages.

**Definition 15.6.4 (Garbage Collection)** The process in an SSD of selecting a block that contains many invalid pages, copying the pages that are still valid to free pages elsewhere, and then erasing the whole block so that it can be used again is called **garbage collection** (GC).

Garbage collection has three steps: choosing the victim block, migrating the valid pages, and erasing the block. Its cost is the erase cost plus the page-migration cost, and the more pages are migrated, the higher the cost. The simplest victim-selection policy is greedy: choose the block with the fewest valid pages.

Migrating valid pages produces extra writes that the host did not ask for; this is **write amplification**:

$$
\mathrm{WA} = \frac{\text{data written to flash}}{\text{data written by the host}} = \frac{\text{host writes} + \text{GC migration}}{\text{host writes}} \ge 1 .
$$

**Example 15.6.1** Suppose a fraction $u$ of the pages in the reclaimed blocks is still valid on average. Reclaiming one block frees only $(1-u)$ of a block, yet first requires migrating $u$ of a block of data. In the steady state, for every $(1-u)$ block of host data written, the flash writes $(1-u) + u = 1$ block, so $\mathrm{WA} = 1/(1-u)$. For $u = 0.5$ the write amplification is 2, for $u = 0.75$ it is 4, and for $u = 0.9$ it is 10.

:::

The fuller the drive, the higher the fraction of valid pages in the victim blocks, the larger the write amplification, the worse the write performance, and the faster the wear. Remedies include: reserving part of the capacity from the host (over-provisioning, about 7% for consumer drives and more for enterprise drives) so that enough free blocks always exist; having the host use TRIM to tell the drive which logical blocks have been deleted, so that garbage collection need not migrate them ([4.11.8](/4.11.8#sec-8.3.2)); postponing garbage collection as long as possible and running it in the background when idle, so that more pages become invalid; and storing cold and hot data separately, so that the pages in one block tend to become invalid together.

### 15.6.5. Wear Leveling

The number of erasures of a block is limited. If some blocks are erased and written repeatedly they wear out early while the remaining blocks are hardly used. **Wear leveling** keeps the erase counts of the blocks as close as possible to extend the life of the whole drive:

- Dynamic wear leveling: when allocating new blocks and during garbage collection, prefer free blocks with fewer erasures. It balances only among frequently rewritten data; blocks holding data that never changes (static data, cold data) are never reclaimed and so never take part in the balancing.
- Static wear leveling: the controller periodically moves long-unchanged data from lightly worn blocks to heavily worn blocks, freeing the lightly worn blocks to receive frequently rewritten data. It can make the whole drive wear evenly, at the cost of extra moves (which increase write amplification).

The amount of data written by the host times the write amplification is the amount of writing the flash actually undergoes. The lifetime of an SSD is often specified as TBW (total bytes written) or DWPD (drive writes per day that can be sustained over the warranty period); write-intensive enterprise drives can reach 3 DWPD or more, and read-intensive QLC drives are below 1.

Besides this, the FTL is also responsible for bad-block management (factory bad blocks and blocks that fail in use), data refresh against read disturb and retention decay, power-loss protection (enterprise drives use capacitors to ensure that data in the cache is written to flash), and, in TLC/QLC drives, using part of the capacity as an SLC write cache: a write first completes quickly in SLC mode and is moved to TLC/QLC when the drive is idle, and once the cache is full the write speed drops markedly.

### 15.6.6. Interfaces and Performance

SSDs were first made with the same form factor and interface as hard disks so that they could replace them directly. SATA 3.0 has a line rate of $6\,\mathrm{Gb/s}$ with 8b/10b coding, for an effective bandwidth of about $600\,\mathrm{MB/s}$; the sequential read/write of a SATA SSD is about $550\,\mathrm{MB/s}$, capped by the interface, and its AHCI protocol was designed for hard disks and has only one command queue of depth 32. SATA is today used mainly for hard disks and older SSDs.

**Definition 15.6.5 (NVMe)** The host controller interface and command set designed for non-volatile memory attached to PCIe is called **NVMe** (NVM Express). It creates in main memory a separate submission queue and completion queue for each processor core (up to 65 535 I/O queues, each up to 65 536 entries deep); the device fetches commands and writes completion entries by DMA and notifies the cores with MSI-X interrupts.

An NVMe SSD usually takes 4 PCIe lanes, and its bandwidth doubles with each PCIe generation (for the structure and generations of PCIe see [4.10.16](/4.10.16)); form factors include M.2, U.2, and the data-center EDSFF (E1.S, E3.S). The table below gives typical orders of magnitude (specific values depend on the model):

| | Hard disk (7200 rpm) | SATA SSD | NVMe, PCIe 4.0 ×4 | NVMe, PCIe 5.0 ×4 |
|---|---|---|---|---|
| Sequential read | ~$250\,\mathrm{MB/s}$ | ~$550\,\mathrm{MB/s}$ | ~$7\,\mathrm{GB/s}$ | ~$14\,\mathrm{GB/s}$ |
| Sequential write | ~$250\,\mathrm{MB/s}$ | ~$500\,\mathrm{MB/s}$ | ~$5$-$7\,\mathrm{GB/s}$ | ~$10$-$14\,\mathrm{GB/s}$ |
| Random 4 KiB read latency | ~$10\,\mathrm{ms}$ | ~$100\,\mathrm{\mu s}$ | tens of $\mathrm{\mu s}$ | tens of $\mathrm{\mu s}$ |
| Random 4 KiB read IOPS (deep queue) | ~$200$ | ~$10^5$ | ~$10^6$ | ~$1.5$-$3 \times 10^6$ |
| Command queues | 1, depth 32 | 1, depth 32 | up to about $6.5 \times 10^4$ | same |

Random-read IOPS differ by more than four orders of magnitude, which is the fundamental reason SSDs have replaced hard disks as system drives. At such speeds software overhead becomes the bottleneck: at 1 million requests per second each request has only about one microsecond of CPU time, which is why the operating system rewrote its block layer ([4.11.8](/4.11.8)).

## 15.7. Hard Disks, SSDs, and the Storage Hierarchy

| | Hard disk | Solid-state drive |
|---|---|---|
| Medium and principle | Magnetization reversals on rotating platters, mechanical positioning | Charge in NAND flash cells, purely electronic access |
| Random access latency | Milliseconds (seek + rotation) | Tens of microseconds |
| Sequential bandwidth | Hundreds of MB/s | Several GB/s to over ten GB/s |
| Read/write symmetry | Reads and writes similar, can be rewritten in place | Page write, block erase, no in-place rewrite, writes slower than reads |
| Lifetime limit | Mechanical wear and head failure, little related to the amount written | Limited erase cycles, directly related to the amount written |
| Price per TB | Lowest | A few times that of hard disks |
| Capacity per drive | 30 TB class | A few TB for consumers, over 100 TB for data-center QLC drives |
| Power and shock resistance | Motors and mechanical parts, sensitive to shock | Low power, shock-resistant |
| Main uses | Large-capacity cold data with mostly sequential access | System drives, **databases**, hot data, caches |

In the storage hierarchy, going from top to bottom each level is larger, cheaper, and slower than the one above: registers, cache (SRAM), main memory (DRAM), SSD, hard disk, magnetic tape. The arrival of the SSD filled the gap of five orders of magnitude between DRAM (about $100\,\mathrm{ns}$) and the hard disk (about $10\,\mathrm{ms}$). Tape sits at the bottom: it allows only sequential access and positioning takes tens of seconds, but it is the cheapest per TB, consumes no power when stored offline, and lasts long, so it remains the main medium for data-center archives. The hierarchy works because of **locality of reference**: an upper level holds the most frequently accessed part of the level below, for example an SSD used as the cache tier of a hard disk array, or main memory used as the **page cache** of files.

## Summary

- Secondary storage is the bottom of the memory hierarchy: non-volatile, large, cheap, slow, and accessed in blocks. A disk is a direct-access storage device, and tape is a sequential-access storage device.
- Magnetic surface storage encodes information in magnetization reversals. Recording codes (Definition 15.2.1) are judged by coding efficiency and self-clocking ability: NRZ and NRZ1 have 100% efficiency but are not self-clocking, RZ, PM, and FM are self-clocking but have 50% efficiency, and MFM achieves both. Modern hard disks use RLL-type modulation codes, PRML detection, and LDPC error correction.
- A hard disk (Definition 15.3.1) is organized into tracks, sectors, and cylinders (Definition 15.3.2), with zoned bit recording and logical block addresses. Access time = seek + rotation + transfer + controller (Formula 15.3.1); mechanical positioning dominates, and bandwidth is obtained only by contiguous placement and batched transfers (Example 15.3.1). SMR and HAMR continue to raise capacity (Definition 15.3.3).
- Reliability is measured by MTTF, availability $= \mathrm{MTTF}/(\mathrm{MTTF}+\mathrm{MTTR})$ (Definition 15.4.1), and the annual failure rate is in Definition 15.4.2; an array of $N$ independent disks has an MTTF reduced to $1/N$ of a single disk.
- RAID uses striping to raise performance and mirroring or parity to raise availability. A disk failure is a detectable erasure, so a single XOR parity can recover one disk; the parity disk of RAID 4 is a bottleneck, RAID 5 distributes the parity, and RAID 6 tolerates two failed disks with P (XOR) and Q (Reed-Solomon over $\mathrm{GF}(2^8)$). Large disks take long to rebuild and have a high probability of hitting a URE, so RAID 6 and erasure codes have become mainstream.
- An SSD (Definition 15.6.1) uses NAND flash as the medium: floating-gate or charge-trap cells (Definition 15.6.2) with 1-4 bits per cell (Definition 15.6.3), and 3D NAND now exceeds 300 layers. Pages are written and blocks erased, in-place rewriting is impossible, and the number of erase cycles is limited; the FTL handles address mapping, garbage collection (Definition 15.6.4), and wear leveling, and the write amplification is $1/(1-u)$ (Example 15.6.1).
- Interfaces have progressed from SATA (about $550\,\mathrm{MB/s}$) to NVMe over PCIe (Definition 15.6.5; about $14\,\mathrm{GB/s}$ for PCIe 5.0 ×4), with random IOPS more than four orders of magnitude above hard disks.

## Questions

1. For the bit sequence 0110100, draw the write-current waveforms of NRZ1, FM, and MFM (assume the initial current is negative) and count the reversals of each.

   **Answer** Rules: NRZ1 reverses in the middle of each 1 bit cell; FM reverses at the start of every bit cell and once more in the middle of a 1; MFM reverses in the middle of a 1 and between two consecutive 0s (at the start of the second 0).

   - NRZ1: three 1s, so 3 reversals (in the middle of bits 2, 3, and 5).
   - FM: one reversal at the start of each of the 7 bit cells and one in the middle of each of the three 1s, 10 in all.
   - MFM: one in the middle of each of the three 1s; the only consecutive 0s are bits 6 and 7, with a reversal at the start of bit 7; bit 1 is a 0 but has no 0 before it (the convention outside the sequence is to treat it as 1), so no reversal. 4 in all.

   The number of reversals of MFM is close to that of NRZ1, but adjacent reversals are separated by no more than two bit cells, so it is self-clocking.
2. A hard disk rotates at $7200\,\mathrm{rpm}$, has an average seek time of $8\,\mathrm{ms}$, $2.5\,\mathrm{MB}$ per outer track, and a controller overhead of $0.2\,\mathrm{ms}$. (a) What is the sustained transfer rate at the outer edge? (b) What is the average time to read 64 KiB at random at the outer edge? (c) What percentage of the sustained transfer rate is the resulting throughput?

   **Answer** (a) There are $7200/60 = 120$ revolutions per second, so the transfer rate is $2.5\,\mathrm{MB} \times 120 = 300\,\mathrm{MB/s}$.

   (b) The average rotational latency is half a revolution $= 0.5/120\,\mathrm{s} = 4.17\,\mathrm{ms}$; the transfer takes $65\,536\,\mathrm{B} / (300 \times 10^6\,\mathrm{B/s}) = 0.22\,\mathrm{ms}$. The total is $8 + 4.17 + 0.22 + 0.2 = 12.6\,\mathrm{ms}$.

   (c) The throughput is $65\,536\,\mathrm{B}/12.6\,\mathrm{ms} \approx 5.2\,\mathrm{MB/s}$, only about 1.7% of the sustained transfer rate. To reach half the bandwidth, the transfer time of a single request must equal the positioning time (about $12.4\,\mathrm{ms}$), that is, about $3.7\,\mathrm{MB}$.
3. Why can RAID 3 recover an entire failed disk with a single parity bit, while one parity bit in main memory can only detect errors and not correct them?

   **Answer** In main memory the position of the error is unknown, and a parity code with distance 2 can only discover that an error occurred, not which bit is wrong. A disk failure is detectable: the disk does not respond, or the sector's error-correcting code reports that it cannot be read, so the controller knows which disk is lost; this is an erasure, not an error. For erasures, a code with distance $d$ can recover $d-1$ of them, and parity ($d = 2$) can recover exactly one: the lost block $=$ the XOR of all the other blocks (including the parity block).
4. A RAID 5 array has 5 disks. Compare the number of I/Os for the following two writes: (a) rewriting a single data strip; (b) rewriting a full stripe (4 data strips). If each disk can do 200 random I/Os per second, how many random small writes per second can the array sustain?

   **Answer** (a) A small write must read the old data, read the old parity, write the new data, and write the new parity, 4 I/Os in all (subtractive parity; alternatively one can read the other 3 data strips of the same stripe and recompute the parity, 5 I/Os, which does not pay off).

   (b) When a full stripe is written, the parity can be computed directly from the 4 new data strips, so only 5 writes are needed and no reads, an average of 1.25 I/Os per data strip.

   Random small writes: each takes 4 I/Os spread over all 5 disks, the array has $5 \times 200 = 1000$ I/Os/s in all, and so it can sustain $1000/4 = 250$ small writes per second, only slightly better than a single disk. This is the small-write problem, and the reason RAID 5 is unsuited to write-intensive random workloads.
5. In the P+Q scheme of RAID 6, the two data disks $D_1$ and $D_3$ fail at the same time. Write the expression that recovers $D_1$, and explain why Q cannot also be taken as the XOR of the blocks.

   **Answer** From the surviving blocks compute $P' = P \oplus \bigoplus_{i \ne 1, 3} D_i = D_1 \oplus D_3$ and $Q' = Q \oplus \bigoplus_{i \ne 1,3} g^i D_i = g D_1 \oplus g^3 D_3$. Then

   $$
   D_1 = \frac{Q' \oplus g^3 P'}{g \oplus g^3}, \qquad D_3 = P' \oplus D_1 .
   $$
   If Q were also an XOR, the two equations would be identical and give only one condition on $D_1 \oplus D_3$, which cannot solve for two unknown blocks. The coefficients $g^i$ of the blocks in Q are all different, which is what makes the two equations linearly independent.
6. A 2 TB TLC SSD has a rated endurance of 1500 P/E cycles. The user writes 100 GB per day, and the write amplification is about 3 when the drive is nearly full. Ignoring over-provisioning, how many years can this drive last according to endurance? What if the write amplification drops to 1.5?

   **Answer** The total writing the flash can withstand is about $2\,\mathrm{TB} \times 1500 = 3000\,\mathrm{TB}$. The flash actually writes $100\,\mathrm{GB} \times 3 = 300\,\mathrm{GB}$ per day, so it lasts $3000\,\mathrm{TB}/0.3\,\mathrm{TB} = 10\,000$ days, about 27 years. With a write amplification of 1.5 it is about 55 years. For ordinary users endurance is rarely the limiting factor; only for database or log workloads that write the whole drive several times a day must the drive be chosen by DWPD and the write amplification be reduced (over-provisioning, TRIM, sequential writes).
7. (Open question) Why is it said that the FTL of an SSD and a **log-structured file system** are "the same idea implemented at different levels"? What problems arise when both layers perform garbage collection?

   **Answer** Both turn overwrites into appends: new data is written to a new location, the mapping is updated, the old location is marked invalid, and background cleaning (garbage collection) later reclaims the space. An LFS does this to turn random writes into sequential writes for hard disks; an FTL does it because flash cannot be rewritten in place.

   When a log-structured **file system** or key-value store (such as an LSM tree) runs on an SSD, the file-system layer and the FTL layer each perform garbage collection without seeing each other's information: the writes produced by migrating data in the upper layer are amplified once more in the lower layer (the write amplifications multiply), and the cleaning of the two layers may also happen at the same time, causing latency jitter. The remedy is to let the upper layer manage the flash blocks directly: ZNS (Zoned Namespaces) divides the drive into zones that can only be written sequentially and lets the host decide when to reset a zone, leaving the FTL only a thin layer, so that host and drive no longer duplicate garbage collection.
