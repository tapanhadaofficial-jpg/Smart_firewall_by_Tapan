def block_ip(ip):
    import subprocess

    rule_name = f"Block {ip}"

    command = f'netsh advfirewall firewall add rule name="{rule_name}" dir=in action=block remoteip={ip}'
    subprocess.run(command, shell=True)

    print(f"[+] Blocked {ip}")