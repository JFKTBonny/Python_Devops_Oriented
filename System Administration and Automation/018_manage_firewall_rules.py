# Script: 018_manage_firewall_rules.py

import shlex
import subprocess

RULES_FILE = "/etc/iptables/rules.v4"  # Loaded at boot by the iptables-persistent package

def run_command(command, input_text=None):
    """
    Executes a command and returns its output. Raises if the command fails.
    :param command: Command to execute as a list of strings.
    :param input_text: Optional text to send to the command's standard input.
    """
    result = subprocess.run(command, input=input_text, check=True, capture_output=True, text=True)
    return result.stdout

def add_firewall_rule(rule):
    """
    Adds a firewall rule using iptables.
    :param rule: The iptables rule to add as a string.
    """
    run_command(["sudo", "iptables", *shlex.split(rule)])
    print(f"Firewall rule added: {rule}")

def save_firewall_rules():
    """
    Saves the current iptables rules so they survive a reboot.
    """
    rules = run_command(["sudo", "iptables-save"])
    run_command(["sudo", "tee", RULES_FILE], input_text=rules)
    print(f"Firewall rules saved to {RULES_FILE}.")

if __name__ == "__main__":
    try:
        # Example usage: Adding a rule to accept HTTP traffic
        add_firewall_rule("-A INPUT -p tcp --dport 80 -j ACCEPT")
        save_firewall_rules()
    except subprocess.CalledProcessError as e:
        print(f"Command failed: {shlex.join(e.cmd)}")
        print(f"Details: {e.stderr.strip()}")
