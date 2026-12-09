# MAC Address Changer — Educational (Isolated VM Only)

⚠️ **DISCLAIMER**

This project is a **university lab exercise** demonstrating how to change
a network interface's MAC address in an **isolated Virtual Machine
environment**. Changing MAC on networks you do not own may violate
policy or law.

---

## 📋 Overview

A Python script that changes the MAC address of a Linux network
interface using `ip link` commands, then verifies the change.

| Component | Description |
|-----------|-------------|
| `mac_changer_edu.py` | Main script |
| `iproute2` | Provides `ip` command (preinstalled on Linux) |

---

## 🎯 What This Lab Demonstrates

1. **Network interfaces** — how Linux names them (`eth0`, `wlan0`)
2. **MAC addresses** — format and purpose
3. **`ip link` commands** — modern replacement for `ifconfig`
4. **Subprocess safety** — using lists instead of `shell=True`
5. **Regex validation** — verifying MAC format before applying

---

## 🛡️ Safety Measures

- ✅ Clear educational disclaimer
- ✅ Uses `ip link` (modern, safe)
- ✅ Input validation (MAC format)
- ✅ `try/except` for clean failures
- ✅ No network traffic — purely local interface config

---

## ⚙️ Requirements

- Python 3.8+
- Linux (Kali/Ubuntu) with `iproute2` (preinstalled)
- **root privileges** (or sudo)
- VirtualBox/VMware with **Host-Only network**

---

## 📥 Download & Installation

### Step 1 — Clone the repository

```bash
cd mac-changer-edu
sudo python3 mac_changer_edu.py -i eth0 -m 00:11:22:33:44:55
