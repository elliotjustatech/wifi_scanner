# WiFi Scanner 🛜

A simple network scanner that discovers devices connected to your local network using ARP requests.

## What it does

Sends broadcast ARP requests to a given IP range and lists all devices that respond, showing their **IP address** and **MAC address**.

## Requirements

- Python 3
- [Scapy](https://scapy.net/) (`pip install scapy`)
- **Linux only** — this script uses raw sockets, which require root privileges and don't work reliably on Windows (Windows doesn't have a native terminal/tooling setup for raw packet crafting like Linux does — you'd need Npcap and extra config, so it's not guaranteed to work out of the box).

## Usage

```bash
sudo python3 wifi_scanner.py
```

You'll be prompted to enter an IP range in CIDR notation, for example:

```
Enter your WiFi IP: 192.168.1.0/24
```

The script will then print all devices found on the network:

```
IP: 192.168.1.1 | MAC: aa:bb:cc:dd:ee:ff
IP: 192.168.1.15 | MAC: 11:22:33:44:55:66
```

## Note

Requires `sudo`/root since raw ARP packets can't be sent without elevated privileges.

## Disclaimer

For use on networks you own or have permission to scan. Unauthorized network scanning may be illegal depending on your jurisdiction.
