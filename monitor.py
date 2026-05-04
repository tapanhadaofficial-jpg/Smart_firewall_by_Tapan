import psutil
from collections import Counter
from blocker import block_ip

# General safe settings
THRESHOLD = 8   # normal detection level

# Safe IPs (never block)
WHITELIST = ["127.0.0.1", "0.0.0.0"]

def monitor_connections():
    connections = psutil.net_connections()
    ip_list = []

    for conn in connections:
        if conn.raddr:
            ip = conn.raddr.ip
            port = conn.raddr.port

            # Ignore normal web traffic
            if port not in [80, 443]:
                ip_list.append(ip)

    count = Counter(ip_list)

    normal = {}
    suspicious = {}
    blocked = []

    for ip, freq in count.items():

        # Skip safe IPs
        if ip in WHITELIST:
            normal[ip] = freq
            continue

        # Detection logic
        if freq > THRESHOLD:
            suspicious[ip] = freq
            block_ip(ip)
            blocked.append(ip)
        else:
            normal[ip] = freq

    return normal, suspicious, blocked