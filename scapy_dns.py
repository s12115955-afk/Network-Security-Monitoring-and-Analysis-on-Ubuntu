from scapy.all import rdpcap, DNS, DNSQR

packets = rdpcap("packet_capture.pcap")

domains = []

for packet in packets:
    if DNS in packet and packet[DNS].qr == 0 and DNSQR in packet:
        domain = packet[DNSQR].qname.decode()
        domains.append(domain)

print("DNS Queries:")

for domain in sorted(set(domains)):
    print(domain)
