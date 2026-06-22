from scapy.all import sniff
from datetime import datetime

def process_packet(packet):
    if packet.haslayer("IP"):
        timestamp = datetime.now().strftime("%H:%M:%S")

        print(
            f"[{timestamp}] "
            f"{packet['IP'].src} -> {packet['IP'].dst} "
            f"Protocol: {packet['IP'].proto}"
        )

print("Capturing packets...")
sniff(prn=process_packet, count=50)