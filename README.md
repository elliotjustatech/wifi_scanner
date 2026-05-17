# Simple ARP Network Scanner (Linux Only)

A lightweight Python tool to discover active devices in a local network using ARP packets.

⚠️ **IMPORTANT: Works ONLY on Linux. Windows is not supported.**

## Installation & Usage
1. Install dependency:
   pip install scapy

2. Run with root privileges:
   sudo python wifi_scanner.py

3. Enter your network range when prompted (e.g., 192.168.0.1/24)

## Example Output
IP: 192.168.0.1 | MAC: a2:90:a7:ea:16:b7
IP: 192.168.0.7 | MAC: 48:29:e4:47:e1:c2
