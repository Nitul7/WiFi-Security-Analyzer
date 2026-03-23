# scanner.py
import subprocess

def scan_wifi():
    """
    Scan WiFi networks using Windows 'netsh' command
    Returns a list of dicts with: ssid, signal, encryption
    """
    networks = []

    cmd = ["netsh", "wlan", "show", "networks", "mode=bssid"]
    result = subprocess.run(cmd, capture_output=True, text=True)

    ssid = ""
    signal = ""
    encryption = ""

    for line in result.stdout.splitlines():
        line = line.strip()

        if line.startswith("SSID"):
            parts = line.split(" : ")
            if len(parts) > 1:
                ssid = parts[1]

        if line.startswith("Signal"):
            parts = line.split(" : ")
            if len(parts) > 1:
                # Convert % to number
                signal = int(parts[1].replace("%", ""))

        if line.startswith("Authentication"):
            parts = line.split(" : ")
            if len(parts) > 1:
                encryption = parts[1]

        # Add network when all fields are found
        if ssid and signal and encryption:
            networks.append({
                "ssid": ssid,
                "signal": signal,
                "bssid": "",  # optional
                "channel": "",  # optional
                "encryption": encryption
            })
            ssid = ""
            signal = ""
            encryption = ""

    return networks