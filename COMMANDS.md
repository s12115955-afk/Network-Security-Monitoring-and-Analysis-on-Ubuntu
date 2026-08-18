# Main Commands Used

## TShark

```bash
tshark -D
tshark -i enp0s3 -a duration:30 -w capture.pcapng
tshark -r capture.pcapng -q -z io,phs
tshark -r capture.pcapng -q -z conv,ip
tshark -r dns_capture.pcapng -Y dns
```

## tcpdump

```bash
sudo tcpdump -i enp0s3 -c 50 -w packet_capture.pcap
sudo tcpdump -nn -r packet_capture.pcap tcp
sudo tcpdump -nn -r packet_capture.pcap udp
sudo tcpdump -nn -r packet_capture.pcap port 53
sudo tcpdump -nn -r packet_capture.pcap port 443
```

## Nmap

```bash
nmap -sV 192.168.56.101
sudo nmap -O 192.168.56.101
sudo nmap -sC -sV 192.168.56.101
sudo nmap -A 192.168.56.101 -oN nmap_advanced_scan.txt
```

## Suricata

```bash
sudo suricata -T -c /etc/suricata/suricata.yaml
sudo suricata -c /etc/suricata/suricata.yaml -i enp0s8
sudo nmap -sS -p 1-1000 192.168.56.101
sudo cat /var/log/suricata/fast.log
```

## Zeek

```bash
/opt/zeek/bin/zeek -r ../packet_capture.pcap
cat conn.log | /opt/zeek/bin/zeek-cut id.orig_h id.orig_p id.resp_h id.resp_p proto service
cat dns.log | /opt/zeek/bin/zeek-cut id.orig_h query qtype_name answers
cat weird.log | /opt/zeek/bin/zeek-cut ts id.orig_h id.resp_h name addl
```
