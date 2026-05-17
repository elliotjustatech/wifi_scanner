import scapy
from scapy.all import ARP, Ether, srp
def scan(ip_range):
    broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request = ARP(pdst=ip_range)
    packet = broadcast / arp_request
    answered_list = srp(packet, timeout=2, verbose=False)[0]
    for element in answered_list:
        print(f"IP: {element[1].psrc} | MAC: {element[1].hwsrc}")
pipa = input("Enter your WiFi IP:")
scan(pipa)