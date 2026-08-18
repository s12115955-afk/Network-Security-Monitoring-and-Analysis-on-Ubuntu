from scapy.all import rdpcap, IP, TCP, UDP

packets = rdpcap("packet_capture.pcap")

for packet in packets:
    if IP in packet:
        src = packet[IP].src
        dst = packet[IP].dst

        if TCP in packet:
            print("TCP", src, packet[TCP].sport, "->", dst, packet[TCP].dport)
        elif UDP in packet:
            print("UDP", src, packet[UDP].sport, "->", dst, packet[UDP].dport)
