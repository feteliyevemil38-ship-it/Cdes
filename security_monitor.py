#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Security Monitor for Termux
===========================

This script is designed to monitor network connections and detect suspicious
activities on a Termux instance. It provides a simple command-line interface
to display active connections and identify potential brute-force attacks by
analyzing SSH logs.

**Features:**
- List all active network connections.
- Identify established connections and their remote IP addresses.
- Monitor SSH logs for failed login attempts.
- Detect multiple failed login attempts from a single IP address.
- User-friendly CLI to present security information.

**Usage:**
1. Make the script executable: `chmod +x security_monitor.py`
2. Run the script: `./security_monitor.py`

**Disclaimer:**
This tool is for educational and ethical purposes only. It is intended to
help you monitor your own system for unauthorized access attempts. The author
is not responsible for any misuse of this tool.
"""

import subprocess
import re
from collections import defaultdict

def get_network_connections():
    """
    Executes the 'netstat -ntu' command to get a list of active network connections.
    """
    print("\n[+] Getting active network connections...")
    try:
        result = subprocess.run(['netstat', '-ntu'], capture_output=True, text=True, check=True)
        print(result.stdout)
    except FileNotFoundError:
        print("[-] 'netstat' command not found. Please make sure it's installed and in your PATH.")
    except subprocess.CalledProcessError as e:
        print(f"[-] An error occurred while running netstat: {e}")

def detect_failed_ssh_logins(threshold=5):
    """
    Analyzes SSH logs using 'logread' to detect potential brute-force attacks.
    """
    print("\n[+] Analyzing SSH logs for failed login attempts...")
    log_command = ['logread', '-s', 'sshd']

    try:
        result = subprocess.run(log_command, capture_output=True, text=True, check=False)
        if result.returncode != 0 or not result.stdout:
            print("[-] Could not read SSH logs using 'logread'. No sshd activity or logs found.")
            return

        logs = result.stdout
        failed_login_pattern = re.compile(r"Failed password for .* from ([\d\.]+) port \d+")
        ip_counts = defaultdict(int)

        for line in logs.splitlines():
            match = failed_login_pattern.search(line)
            if match:
                ip_address = match.group(1)
                ip_counts[ip_address] += 1

        print("[+] SSH log analysis complete.")
        suspicious_ips_found = False
        for ip, count in ip_counts.items():
            if count >= threshold:
                if not suspicious_ips_found:
                    print("\n[!] Suspicious Activity Detected (Potential Brute-Force Attack):")
                    suspicious_ips_found = True
                print(f"  - IP: {ip} -> {count} failed attempts")

        if not suspicious_ips_found:
            print("[+] No suspicious SSH activity detected.")

    except FileNotFoundError:
        print("[-] 'logread' command not found. Please install 'termux-api' for log access.")
    except Exception as e:
        print(f"[-] An error occurred during SSH log analysis: {e}")

def display_menu():
    """Displays the main menu to the user."""
    print("\n" + "="*35)
    print("  Ethical Hacker Security Monitor Menu  ")
    print("="*35)
    print("1. Show Active Network Connections")
    print("2. Analyze SSH Logs for Attacks")
    print("3. Run All Checks")
    print("4. Exit")
    print("="*35)

def main():
    """
    Main function to run the security monitor with a user-friendly menu.
    """
    while True:
        display_menu()
        choice = input("Enter your choice [1-4]: ")

        if choice == '1':
            get_network_connections()
        elif choice == '2':
            detect_failed_ssh_logins()
        elif choice == '3':
            print("\n[+] Running all security checks...")
            get_network_connections()
            detect_failed_ssh_logins()
            print("\n[+] All checks complete.")
        elif choice == '4':
            print("\n[+] Thank you for using the Ethical Hacker Security Monitor. Stay safe!")
            break
        else:
            print("\n[-] Invalid choice. Please select a valid option from the menu.")

if __name__ == '__main__':
    main()
