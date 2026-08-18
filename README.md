# Network Security Monitoring and Analysis on Ubuntu

## Project Overview

This project demonstrates a practical network-security monitoring and analysis workflow on Ubuntu using VirtualBox and Metasploitable2. The completed work covers packet capture, traffic analysis, service discovery, IDS monitoring, and anomaly detection using Wireshark/TShark, tcpdump, Nmap, Scapy, Suricata, and Zeek.

## Laboratory Environment

- Ubuntu 24.04 in Oracle VirtualBox
- Metasploitable2 as the intentionally vulnerable target
- NAT interface for Internet access
- Host-Only interface for the isolated lab network
- Ubuntu Host-Only IP: `192.168.56.103`
- Metasploitable2 IP: `192.168.56.101`

## Completed Skills

1. Analyzing Network Traffic with Wireshark
2. Performing Network Traffic Analysis with TShark
3. Performing Network Packet Capture Analysis
4. Scanning Network with Nmap Advanced Techniques
5. Analyzing Network Packets with Scapy
6. Detecting Network Scanning with IDS Signatures
7. Configuring Suricata for Network Monitoring
8. Performing Network Traffic Analysis with Zeek
9. Detecting Network Anomalies with Zeek

The planned tenth skill, ARP-poisoning detection, was not completed and is listed as future work in the report.

## Repository Structure

```text
Report/
Presentation/
Codes/
Suricata/
Results/
Screenshots/
```

## Main Results

- Captured and analyzed TCP, UDP, DNS, TLS, and HTTPS traffic.
- Identified top talkers, endpoints, destination ports, DNS queries, and network IOCs.
- Detected services and operating-system characteristics on Metasploitable2 with Nmap.
- Used Scapy to programmatically parse PCAP traffic and DNS queries.
- Configured Suricata with a custom SYN-scan detection rule.
- Suricata generated 982 alerts for the controlled Nmap SYN scan in the isolated lab.
- Zeek generated structured `conn.log`, `dns.log`, and `weird.log` output and identified protocol anomalies.

## Important Safety Note

All active scanning and IDS experiments were performed only inside an isolated, authorized VirtualBox lab against Metasploitable2.

## Report

The final report is available in `Report/Network_Security_Monitoring_and_Analysis_Ubuntu.pdf`.

## Presentation

The presentation slides are available in the `Presentation/` folder.
