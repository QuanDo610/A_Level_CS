# 🏆 CAMBRIDGE AS LEVEL CS (9618) - CHAPTER 1 & 2 MASTER REVISION GUIDE
**Subject:** 9618 Computer Science (Paper 1 Theory Fundamentals)  
**Objective:** Complete theoretical mastery • Zero-loss keyword precision • Grade A / A* Target

---

## 🏛️ PART 1: THE CAMBRIDGE MARKING PRINCIPLES (HOW MARKS ARE WON & LOST)

Cambridge examiners use **positive point-based marking**. Below is a concrete demonstration of how student responses earn **0%, 33%, 66%, or 100%** on standard exam questions.

### 🔍 Case Study 1: "Explain why lossy compression is unsuitable for program files or text files." [2 Marks]

* ❌ **0 / 2 Marks (Vague / Everyday language):**  
  *"Because the file gets broken and will not open properly."*  
  *(Examiner Comment: No technical keywords. Does not explain what lossy compression actually does).*
* ⚠️ **1 / 2 Marks (Partial credit - 50%):**  
  *"Lossy compression removes data permanently from the file."*  
  *(Examiner Comment: Earns 1 mark for stating data is permanently removed, but fails to explain the direct impact on text/code).*
* ✅ **2 / 2 Marks (Full marks - 100%):**  
  *"1. Lossy compression permanently discards data [1].  
  2. For text/program files, any missing character or altered binary bit results in syntax errors, corrupted words, or complete loss of code execution integrity [1]."*

---

### 🔍 Case Study 2: "Describe the sequence of steps taken by an end-station under the CSMA/CD protocol when a collision occurs." [3 Marks]

* ❌ **0 / 3 Marks:**  
  *"The computer sees a problem and sends the message again after a bit."*  
  *(Examiner Comment: Zero technical terms; inaccurate sequence).*
* ⚠️ **1 / 3 Marks (33%):**  
  *"The computer stops sending and waits a few seconds before retrying."*  
  *(Examiner Comment: Earns 1 mark for halting transmission. Misses jamming signal and random backoff mechanism).*
* ⚠️ **2 / 3 Marks (66%):**  
  *"The station halts transmission immediately [1] and waits a random amount of time before re-listening and sending [1]."*  
  *(Examiner Comment: Misses the mark point for broadcasting the jamming signal to alert other nodes).*
* ✅ **3 / 3 Marks (100%):**  
  *"1. The station immediately halts data transmission upon detecting the collision [1].  
  2. It transmits a **jamming signal** to notify all connected stations on the network segment [1].  
  3. It waits for a **random backoff time period** before re-sensing the carrier and attempting retransmission [1]."*

---

## 📘 PART 2: CHAPTER 1 - INFORMATION REPRESENTATION (ESSENTIAL CONCEPTS)

### 1. Number Systems & Binary Calculations
* **Hexadecimal Advantage:** Much more compact representation than binary (1 hex digit = 4 bits / 1 nibble); significantly reduces human transcription errors; easier to read and debug memory addresses/colour codes.
* **Two's Complement (Signed Integers):**
  * Formation: Invert all bits (One's complement) + add 1.
  * Range for $n$ bits: $-2^{n-1}$ to $+2^{n-1}-1$ (For 8-bit: $-128$ to $+127$).
  * **Overflow:** Occurs when an arithmetic operation produces a result exceeding the allocated bit range (e.g. adding two positive numbers yields a negative sign bit).
* **Binary Coded Decimal (BCD):**
  * Each denary digit (0–9) is encoded individually into a 4-bit nibble.
  * **Applications:** 7-segment digital displays (digital clocks, calculators), financial calculations (eliminates floating-point rounding errors).
  * **Correction Rule:** If a nibble sum is $> 9$ ($1001_2$) or produces a carry, **add $0110_2$ (denary 6)** to that nibble.

### 2. Character Sets
* **ASCII:** 7-bit (128 characters) or 8-bit (Extended ASCII, 256 characters). Only represents Latin/English alphabet and standard control characters.
* **Unicode (UTF-8, UTF-16):** Uses 1 to 4 bytes per character. Supports **all global writing systems, mathematical symbols, historical scripts, and emojis**. Universal and backwards-compatible with ASCII in UTF-8.

### 3. Images: Bitmap vs Vector Graphics
* **Bitmap:** Composed of a 2D grid/matrix of pixels. Subject to pixelation/blurring when enlarged.
  $$\text{File Size (bits)} = \text{Width} \times \text{Height} \times \text{Colour Depth (bits)}$$
  $$\text{File Size (bytes)} = \frac{\text{Width} \times \text{Height} \times \text{Colour Depth}}{8}$$
  $$\text{File Size (KiB)} = \frac{\text{File Size (bytes)}}{1024} \quad|\quad \text{File Size (MiB)} = \frac{\text{File Size (bytes)}}{1024 \times 1024}$$
* **File Header:** Stored at the start of a bitmap file. Contains **Metadata** (Dimensions/Resolution, Colour Depth, Compression algorithm) required by graphic software to reconstruct and render the image correctly.
* **Vector Graphics:** Composed of geometric objects defined by mathematical formulas, drawing lists, and properties (coordinates, stroke colour, fill, line thickness). Scalable to any size without loss of quality.

### 4. Sound Digitisation
* **Process:** Microphone converts acoustic sound wave $\rightarrow$ electrical analogue signal $\rightarrow$ **Band-limiting filter** removes inaudible frequencies/prevents aliasing $\rightarrow$ **ADC (Analogue-to-Digital Converter)** samples amplitude at regular time intervals $\rightarrow$ converts to binary values.
* **Sampling Rate:** Number of samples taken per second (Hz).
* **Sampling Resolution:** Number of bits allocated per sample (determines dynamic range and precision).
* **Nyquist's Theorem:** The sampling rate must be **at least twice ($\ge 2\times$) the highest frequency** present in the sound sample.
$$\text{Sound File Size (bits)} = \text{Sampling Rate (Hz)} \times \text{Resolution (bits)} \times \text{Duration (s)} \times \text{Channels}$$

### 5. Compression Techniques
* **Lossless (RLE, Huffman):** Preserves $100\%$ of original data with zero loss. Essential for executable code, text documents, medical imaging, financial data.
  * *Run-Length Encoding (RLE):* Identifies consecutive sequences of identical data (runs) and stores them as `(Count, Value)` pairs.
* **Lossy (JPEG, MP3, MP4):** Permanently removes redundant or imperceptible data (e.g. frequencies outside human hearing range, subtle colour differences). Drastically reduces file size for streaming and multimedia.

---

## 🌐 PART 3: CHAPTER 2 - COMMUNICATION & INTERNET TECHNOLOGIES

### 1. Network Models & Architecture
* **Client-Server Model:** Dedicated central server hosts shared data, controls authentication, manages access rights, and handles network traffic. Clients submit requests to the server.
  * *Benefits:* **Centralised data backup**, **centralised access security/firewall enforcement**, centralised software deployment.
* **Peer-to-Peer (P2P) Model:** Every interconnected node has equal privilege and acts simultaneously as both client and server.
  * *Benefits:* No single point of failure; downloads are distributed in parallel chunks across peers, eliminating server bandwidth bottlenecks.
* **Thin-Client vs Thick-Client:**
  * *Thin-Client:* Minimal local hardware; relies on central server for data processing, application execution, and primary storage.
  * *Thick-Client:* Powerful local machine; processes data and runs applications locally with standalone capability.

### 2. Ethernet LAN Hardware & CSMA/CD Protocol
* **Switch:** Inspects incoming packet destination MAC addresses and forwards frames exclusively to the specific physical port of the recipient device. Provides **dedicated point-to-point, full-duplex communication**, completely preventing collisions.
* **CSMA/CD (Carrier Sense Multiple Access with Collision Detection):**
  1. *Carrier Sense:* Station listens to the transmission medium line voltage.
  2. If idle, begins transmission; if busy, waits.
  3. *Collision Detection:* Station continues listening while transmitting.
  4. If a voltage spike (collision) is detected: **Halts transmission immediately** $\rightarrow$ **Broadcasts a 32-bit Jamming Signal** $\rightarrow$ **Waits a random backoff time period** before re-attempting transmission.
* *Note:* Modern switched networks do **NOT** require CSMA/CD because switches isolate collision domains and run full-duplex.

### 3. Transmission Media & Satellite Communication
* **Fibre-Optic vs Twisted-Pair Copper Cable:**
  * *Bandwidth:* Fibre-optic offers vastly superior data transmission rates over gigabit/terabit scales.
  * *Attenuation:* Light pulses in glass suffer minimal signal loss over immense distances (tens of kilometres without repeaters).
  * *Interference:* Fibre-optic is completely **immune to Electromagnetic Interference (EMI)** and cross-talk.
* **GEO vs LEO Satellites:**
  * *GEO (Geostationary, ~35,786 km):* Orbits at Earth's exact rotational velocity (appears stationary); 3 satellites cover the entire planet; **High transmission latency** due to immense physical distance.
  * *LEO (Low Earth Orbit, < 2,000 km):* Orbits rapidly; **Extremely low latency**; requires large constellations (50+ satellites) to provide continuous broadband coverage.

### 4. Bit Streaming & Buffer Dynamics
* **Buffer Function:** A reserved block of memory that temporarily stores incoming media chunks before playback to absorb network jitter and packet arrival delays.
* **Low-Water Mark:** If the buffer level drops to this threshold, the player client sends requests to the server to accelerate data transmission. If it drops to zero, **playback freezes (buffering)**.
* **High-Water Mark:** When the buffer fills to this ceiling, the client temporarily halts incoming downloads to prevent memory overflow.

### 5. IP Addressing, NAT & DNS Resolution
* **IPv4 Address Structure:** 32 bits divided into 4 dotted-decimal bytes (e.g. `192.168.1.1`). Split into **Network ID (NetID)** and **Host ID**.
  * *CIDR Notation (e.g. `/26`):* Indicates the prefix length of the NetID. Remaining bits ($32 - 26 = 6$ bits) are for Host IDs ($2^6 = 64$ addresses, 62 usable).
* **Network Address Translation (NAT):**
  * Translates multiple private non-routable IP addresses on a local intranet into a single public routable IP address for internet communication.
  * *Core Purposes:* Conserves scarce public IPv4 address space; conceals internal IP topology to enhance security.
* **IPv6:** 128 bits represented as 8 groups of 4 hexadecimal characters separated by colons. Eliminates IPv4 address exhaustion and supports direct end-to-end routing.
* **DNS (Domain Name System) Resolution Workflow:**
  1. User enters a domain name (URL) into client web browser.
  2. Browser issues a DNS lookup request to the local recursive DNS resolver.
  3. Resolver queries hierarchical DNS database servers (Root $\rightarrow$ Top-Level Domain `.org` $\rightarrow$ Authoritative Name Server).
  4. Authoritative server returns the corresponding numeric IP address to the browser to initiate the TCP connection.
