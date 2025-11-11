# Ethical Hacker Security Monitor for Termux

Welcome to the **Ethical Hacker Security Monitor**, a powerful tool designed to help you monitor your Termux environment for suspicious activities. This script provides a simple yet effective way to keep an eye on network connections and detect potential brute-force attacks against your SSH server.

## 🌟 Features

- **Network Connection Monitoring**: Lists all active TCP/UDP connections, allowing you to see which services are running and what remote addresses are connected to your device.
- **SSH Brute-Force Detection**: Analyzes SSH authentication logs to identify and flag IP addresses that have an excessive number of failed login attempts.
- **User-Friendly Menu**: An easy-to-navigate command-line interface (CLI) that makes it simple to run security checks.
- **Lightweight & Efficient**: Designed specifically for the Termux environment, ensuring low resource consumption.

## 🚀 Getting Started

Follow these instructions to get the security monitor up and running on your system.

### Prerequisites

- **Termux**: This script is designed for the Termux environment on Android.
- **Python**: Ensure you have Python installed. If not, you can install it with `pkg install python`.
- **Net-tools**: The `netstat` command is required for network monitoring. Install it with `pkg install net-tools`.
- **Termux-API (Optional but Recommended)**: For accessing system logs (`logread`), the Termux-API package is needed. Install it with `pkg install termux-api`.

### Installation & Usage

1.  **Clone or Download the Script**:
    Save the `security_monitor.py` script to a directory on your Termux instance.

2.  **Make the Script Executable**:
    Open Termux and navigate to the directory where you saved the script. Run the following command to make it executable:
    ```bash
    chmod +x security_monitor.py
    ```

3.  **Run the Security Monitor**:
    Launch the script with the following command:
    ```bash
    ./security_monitor.py
    ```

4.  **Use the Menu**:
    Once the script is running, you will see a menu with the following options:
    - **1. Show Active Network Connections**: Displays the output of `netstat`, showing all current network connections.
    - **2. Analyze SSH Logs for Attacks**: Scans the SSH logs for repeated failed login attempts from the same IP address.
    - **3. Run All Checks**: Performs both of the above checks sequentially.
    - **4. Exit**: Exits the script.

##  interpretación de los resultados

- **Network Connections**: When you view network connections, pay attention to `ESTABLISHED` connections. These are active, ongoing connections. If you see an IP address you don't recognize, it might be worth investigating.
- **SSH Log Analysis**: The script will flag any IP address with 5 or more failed login attempts (this threshold can be adjusted in the code). If an IP is flagged, it is a strong indicator of a brute-force attack. Consider blocking suspicious IPs using your firewall.

## 📜 Disclaimer

This tool is intended for **educational and ethical purposes only**. Use it to monitor your own systems and protect them from unauthorized access. The author is not responsible for any misuse of this tool. Stay safe and secure!
