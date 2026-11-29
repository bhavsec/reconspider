import json
import nmap


def DefaultPort(Xhost, Yport):
    print('')
    print("Starting port scan with range 22-443")
    nm = nmap.PortScanner()
    result = nm.scan(Xhost, '22-443')
    display(result)


def Customrange(Xhost, Yport):
    print('')
    port_range = input("Enter the range : ").strip()
    print('')
    print("Starting port scan with range %s" % port_range)
    nm = nmap.PortScanner()
    result = nm.scan(Xhost, port_range)
    display(result)


def display(result):
    scan_data = result.get('scan', {})
    if not scan_data:
        print("\nHost seems down or no scan results returned.")
        return
    new = next(iter(scan_data.values()))
    ip_add = new.get('addresses', {})
    print('')
    print("IP Address : %s" % ip_add.get('ipv4', 'Unknown'))
    hosting = new.get('hostnames', [])
    if hosting:
        print('')
        for idx, entry in enumerate(hosting, 1):
            if entry.get('name'):
                print("Hostname %d  : %s" % (idx, entry['name']))
    print('')
    print("Open Ports  : ")
    print('')
    ports = new.get('tcp', {})
    print(json.dumps(ports, indent=4, sort_keys=True))
