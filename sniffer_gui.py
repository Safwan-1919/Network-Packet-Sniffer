import tkinter as tk
from tkinter import ttk, scrolledtext
import scapy.all as scapy
from scapy.sendrecv import sniff
from scapy.arch.windows import get_windows_if_list
import threading
import platform

class PacketSnifferApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Packet Sniffer")
        self.root.geometry("800x600")

        self.sniffing = False
        self.sniff_thread = None

        # --- UI Elements ---
        # Frame for controls
        control_frame = ttk.Frame(self.root, padding="10")
        control_frame.pack(fill=tk.X)

        # Interface selection
        ttk.Label(control_frame, text="Interface:").pack(side=tk.LEFT, padx=(0, 5))
        self.iface_var = tk.StringVar()
        self.iface_menu = ttk.Combobox(control_frame, textvariable=self.iface_var)
        self.iface_menu.pack(side=tk.LEFT, expand=True, fill=tk.X)
        self.iface_menu['values'] = self.get_interfaces()
        if self.iface_menu['values']:
            self.iface_menu.current(0)

        # Buttons
        self.start_button = ttk.Button(control_frame, text="Start", command=self.start_sniffing)
        self.start_button.pack(side=tk.LEFT, padx=(10, 5))

        self.stop_button = ttk.Button(control_frame, text="Stop", command=self.stop_sniffing, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT)
        
        # Packet display area
        self.packet_display = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, state=tk.DISABLED)
        self.packet_display.pack(expand=True, fill=tk.BOTH, padx=10, pady=(0, 10))

    def get_interfaces(self):
        """Get a list of network interfaces."""
        if platform.system() == "Windows":
            try:
                # Use the directly imported function
                return [iface['name'] for iface in get_windows_if_list()]
            except ImportError:
                # Fallback if the above fails for some reason
                return ["eth0", "lo"] # Placeholder
        else:
            # This works for Linux/macOS
            return [iface.name for iface in scapy.get_if_list()]


    def start_sniffing(self):
        """Starts the packet sniffing thread."""
        self.sniffing = True
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.iface_menu.config(state=tk.DISABLED)

        self.packet_display.config(state=tk.NORMAL)
        self.packet_display.delete(1.0, tk.END)
        self.packet_display.config(state=tk.DISABLED)

        self.sniff_thread = threading.Thread(target=self.sniff_packets, daemon=True)
        self.sniff_thread.start()

    def stop_sniffing(self):
        """Stops the packet sniffing thread."""
        self.sniffing = False
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.iface_menu.config(state=tk.NORMAL)
        # The thread will stop on its own because of the stop_filter in sniff()

    def sniff_packets(self):
        """Target function for the sniffing thread."""
        interface = self.iface_var.get()
        if not interface:
            self.root.after(0, self.update_display, "Error: No interface selected.\n")
            self.stop_sniffing()
            return
            
        sniff(iface=interface, prn=self.process_packet, stop_filter=lambda p: not self.sniffing)

    def process_packet(self, packet):
        """Processes each captured packet and schedules a GUI update."""
        summary = packet.summary()
        self.root.after(0, self.update_display, summary + "\n")

    def update_display(self, text):
        """Inserts text into the packet display area safely."""
        self.packet_display.config(state=tk.NORMAL)
        self.packet_display.insert(tk.END, text)
        self.packet_display.see(tk.END) # Auto-scroll
        self.packet_display.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = PacketSnifferApp(root)
    root.mainloop()
