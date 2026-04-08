import nmap
import sys

def scan_network(target_ip):
    print(f"\n[i] Starting scan on target: {target_ip}")
    nm = nmap.PortScanner()
    
    try:
        print("[i] Scanning in progress... This may take a moment.")
        nm.scan(hosts=target_ip, arguments='-p 1-1024 -sV -O')
        
        for host in nm.all_hosts():
            print(f"\nHost : {host} ({nm[host].hostname()})")
            print(f"State : {nm[host].state()}")
            
            if 'osmatch' in nm[host] and len(nm[host]['osmatch']) > 0:
                print(f"OS Match: {nm[host]['osmatch'][0]['name']}")
            
            for proto in nm[host].all_protocols():
                print(f"----------")
                print(f"Protocol : {proto}")
                
                lport = nm[host][proto].keys()
                for port in sorted(lport):
                    state = nm[host][proto][port]['state']
                    service = nm[host][proto][port]['name']
                    version = nm[host][proto][port].get('version', '')
                    
                    print(f"Port : {port}\tState : {state}\tService : {service} {version}")
                    
    except Exception as e:
        print(f"[-] An error occurred: {e}")

# --- Interactive Execution ---
if __name__ == "__main__":
    print("=== Automated Network Scanner ===")
    target = input("Enter the target IP or range (e.g., 127.0.0.1 or 192.168.1.0/24): ").strip()
    
    if target:
        scan_network(target)
    else:
        print("[-] No target provided. Exiting.")