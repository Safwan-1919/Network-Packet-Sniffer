# Network Packet Sniffer

A simple network packet sniffing tool built with Python and Scapy. It comes in two versions: a command-line interface (CLI) and a graphical user interface (GUI).

## Features

- Captures network packets on a selected interface.
- Displays packet summaries, including layer information and source/destination details.
- GUI provides an easy-to-use interface with start/stop controls and interface selection.

## Prerequisites

- **Python 3:** Make sure Python is installed and added to your system's PATH.
- **Npcap:** Scapy on Windows requires the Npcap packet capture library.
  - Download and install Npcap from the [official website](https://npcap.com).
  - **Important:** During installation, ensure you select the **"Install Npcap in WinPcap API-compatible Mode"** option.

## Installation

1. Clone this repository or download the source files.
   ```sh
   git clone <repository-url>
   cd "Network Packet Sniffer"
   ```

2. Install the required Python packages:
   ```sh
   pip install -r requirements.txt
   ```

## Usage

You must run these scripts with administrator or root privileges to allow for raw packet capture.

### GUI Version

To run the graphical version of the sniffer:

```sh
python sniffer_gui.py
```

1. Select your network interface from the dropdown menu.
2. Click "Start" to begin capturing packets.
3. Click "Stop" to halt the capture.

### Command-Line Version

To run the original command-line version:

```sh
python sniffer.py
```

You may need to manually edit `sniffer.py` to set the correct network interface if it's not already configured.
