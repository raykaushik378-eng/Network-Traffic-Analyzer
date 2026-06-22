from scapy.all import sniff

def process_packet(packet):

    if packet.haslayer("IP"):
        print(
            f"Source: {packet['IP'].src} -> Destination: {packet['IP'].dst}"
        )

print("Capturing packets...\n")

sniff(prn=process_packet, count=20)