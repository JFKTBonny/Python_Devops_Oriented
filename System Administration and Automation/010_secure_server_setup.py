# Script: 010_secure_server_setup.py

import os
import pwd
import subprocess
import sys
from pathlib import Path

# sshd uses the first value it reads, and Debian/Ubuntu include this directory at
# the top of sshd_config, so a "00-" file here overrides the defaults.
SSH_MAIN_CONFIG = Path("/etc/ssh/sshd_config")
SSH_DROP_IN = Path("/etc/ssh/sshd_config.d/00-hardening.conf")
SSH_SETTINGS = "PermitRootLogin no\nPasswordAuthentication no\n"

def run_command(command):
    """
    Executes a command given as a list of arguments. Raises if it fails.
    """
    print(f"Running: {' '.join(command)}")
    subprocess.run(command, check=True)

def has_authorized_key(username):
    """
    Returns True if the user has at least one SSH key to log in with.
    """
    key_file = Path(pwd.getpwnam(username).pw_dir) / ".ssh" / "authorized_keys"
    if not key_file.exists():
        return False
    return any(line.strip() and not line.startswith("#") for line in key_file.read_text().splitlines())

def update_ssh_config(login_user):
    """
    Disables root and password logins over SSH.
    Refuses to continue if that would lock the user out, and undoes the change
    if sshd rejects the new configuration.
    """
    if login_user == "root" or not has_authorized_key(login_user):
        raise RuntimeError(
            f"'{login_user}' cannot log in with an SSH key after this change. "
            "Add a key for a non-root user first (see ssh-copy-id)."
        )
    if "sshd_config.d" not in SSH_MAIN_CONFIG.read_text():
        raise RuntimeError(f"{SSH_MAIN_CONFIG} does not include sshd_config.d; update it by hand.")

    previous = SSH_DROP_IN.read_text() if SSH_DROP_IN.exists() else None
    SSH_DROP_IN.write_text(SSH_SETTINGS)
    try:
        run_command(["sshd", "-t"])  # Validate before applying
    except (subprocess.CalledProcessError, OSError):
        if previous is None:
            SSH_DROP_IN.unlink()
        else:
            SSH_DROP_IN.write_text(previous)
        raise

    # Reload keeps existing sessions open. The unit is "sshd" on Red Hat systems.
    run_command(["systemctl", "reload", "ssh"])
    print("SSH hardened. Test a new login before closing this session.")

def setup_basic_firewall():
    """
    Sets up a basic firewall by blocking a specific IP address.
    Modify this function to include additional firewall rules as needed.
    """
    run_command(["iptables", "-A", "INPUT", "-s", "192.168.1.100", "-j", "DROP"])

def update_system_packages():
    """
    Updates and upgrades the system packages.
    """
    run_command(["apt-get", "update"])
    run_command(["apt-get", "upgrade", "-y"])

if __name__ == "__main__":
    if os.geteuid() != 0:
        sys.exit("Run this script with sudo.")
    try:
        update_ssh_config(os.environ.get("SUDO_USER", "root"))
        setup_basic_firewall()
        update_system_packages()
    except (RuntimeError, subprocess.CalledProcessError, OSError) as e:
        sys.exit(f"Stopped: {e}")
