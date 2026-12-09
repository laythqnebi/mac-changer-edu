"""
⚠️  FOR EDUCATIONAL USE ONLY — ISOLATED VM LAB
MAC address changer demonstration for academic purposes.
Use only in an isolated Virtual Machine environment you own.
Changing MAC on networks you do not own may violate policy/law.
"""

import optparse
import re
import subprocess
import sys


def get_arguments():
    parser = optparse.OptionParser()
    parser.add_option("-i", "--interface", dest="network_interface",
                      help="Network interface (e.g. eth0)")
    parser.add_option("-m", "--mac", dest="new_mac",
                      help="New MAC address (e.g. 00:11:22:33:44:55)")
    options, _ = parser.parse_args()

    if not options.network_interface:
        parser.error("[-] Please specify network interface (-i), use -h for help")
    if not options.new_mac:
        parser.error("[-] Please specify new MAC address (-m), use -h for help")

    if not re.match(r"^([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$", options.new_mac):
        parser.error("[-] Invalid MAC format. Use XX:XX:XX:XX:XX:XX")

    return options


def mac_changer(network_interface, new_mac):
    print(f"[*] Changing MAC for {network_interface} to {new_mac}")
    try:
        subprocess.check_call(["ip", "link", "set", "dev", network_interface, "down"])
        subprocess.check_call(["ip", "link", "set", "dev", network_interface,
                               "address", new_mac])
        subprocess.check_call(["ip", "link", "set", "dev", network_interface, "up"])
        print("[+] Interface updated")
    except subprocess.CalledProcessError as e:
        print(f"[-] Command failed: {e}")
        sys.exit(1)


def get_mac(network_interface):
    try:
        result = subprocess.check_output(
            ["ip", "link", "show", network_interface]
        ).decode("utf-8", errors="replace")
    except subprocess.CalledProcessError:
        print(f"[-] Interface '{network_interface}' not found")
        return None

    match = re.search(r"link/ether\s+([0-9A-Fa-f:]{17})", result)
    return match.group(1) if match else None


def main():
    options = get_arguments()
    interface = options.network_interface
    new_mac = options.new_mac

    original_mac = get_mac(interface)
    if original_mac is None:
        sys.exit(1)
    print(f"[*] Current MAC: {original_mac}")

    mac_changer(interface, new_mac)

    current_mac = get_mac(interface)
    if current_mac and current_mac.lower() == new_mac.lower():
        print(f"[+] Success: MAC is now {current_mac}")
    else:
        print(f"[-] Something went wrong. Current MAC: {current_mac}")
        sys.exit(1)


if __name__ == "__main__":
    main()