from scapy.all import rdpcap, IP
from collections import Counter

packets = rdpcap("packet_capture.pcap")

sources = []
destinations = []

for packet in packets:
    if IP in packet:
        sources.append(packet[IP].src)
        destinations.append(packet[IP].dst)

print("Source IP Statistics:")
for ip, count in Counter(sources).most_common():
    print(ip, count)

print()

print("Destination IP Statistics:")
for ip, count in Counter(destinations).most_common():
    print(ip, count)
