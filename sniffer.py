import scapy.all as scapy

def sniff(interface):
    """
    Captures packets on a given network interface.

    Args:
        interface (str): The network interface to sniff on.
    """
    scapy.sniff(iface=interface, store=False, prn=process_sniffed_packet)

def process_sniffed_packet(packet):
    """
    Processes a captured packet and prints its details.

    Args:
        packet: The captured packet.
    """
    print(packet)

if __name__ == "__main__":
    # Replace "eth0" with your network interface name (e.g., "Wi-Fi", "Ethernet")
    # You can find your interface name by running "ipconfig" on Windows or "ifconfig" on Linux/macOS.
    sniff("Wi-Fi")
