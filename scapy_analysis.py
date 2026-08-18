from scapy.all import rdpcap, TCP, UDP, ICMP, DNS, IP

packets = rdpcap("packet_capture.pcap")

tcp_count = 0
udp_count = 0
icmp_count = 0
dns_count = 0
ip_count = 0

for packet in packets:
    if IP in packet:
        ip_count += 1
    if TCP in packet:
        tcp_count += 1
    if UDP in packet:
        udp_count += 1
    if ICMP in packet:
        icmp_count += 1
    if DNS in packet:
        dns_count += 1

print("Total Packets:", len(packets))
print("IP Packets:", ip_count)
print("TCP Packets:", tcp_count)
print("UDP Packets:", udp_count)
print("ICMP Packets:", icmp_count)
print("DNS Packets:", dns_count)
