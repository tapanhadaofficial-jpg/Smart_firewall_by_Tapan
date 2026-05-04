from scanner import run_scan
from monitor import monitor_connections

if __name__ == "__main__":
    print("=== SMART FIREWALL TOOL ===\n")
    
    run_scan()
    
    print("\n--------------------------\n")
    
    monitor_connections()