# Class 12 — Network Device Inventory Audit

"""
A network administrator has provided an inventory of network devices distributed across different locations.
Each device has a hostname, management IP address, location and a list of configured VLANs.
The network also has a list of approved VLANs and a set of VLANs that must be present on every device.
Your task is to analyze the inventory and generate an audit report organized by device.

For each device, the report must indicate whether it presents any of the following configuration problems:

- Unauthorized VLANs configured on the device.
- Required VLANs missing from its configuration.
- A management IP address shared with one or more other devices. When this occurs, identify the duplicated IP address and all devices using it.

Each device must have its own section in the report, showing the status of these three audit categories. If a device has no problems in a particular category, this must also be clearly indicated.
The report must make it easy for the network administrator to identify which devices require attention and why.
The original inventory must remain unchanged.

Scope: This is a basic network inventory audit exercise based on Class 12 — Dictionaries and previously studied Python fundamentals.
"""

inventory = {
    "R1": {
        "ip": "192.168.1.1",
        "location": "HQ",
        "vlans": [10, 20, 30]
    },
    "SW1": {
        "ip": "192.168.1.2",
        "location": "HQ",
        "vlans": [10, 20, 40]
    },
    "SW2": {
        "ip": "192.168.1.2",
        "location": "Branch",
        "vlans": [10, 50, 99]
    },
    "R2": {
        "ip": "192.168.1.4",
        "location": "Branch",
        "vlans": [10, 20, 50]
    },
    "SW3": {
        "ip": "192.168.1.5",
        "location": "HQ",
        "vlans": [10, 30, 60]
    }
}

approved_vlans = {10, 20, 30, 40, 50}
required_vlans = {10, 20}

hostname_to_ip = {}
duplicate_ip_hostnames = {}
ip_occurrences = {}
duplicate_ips = []
audit_result = {}

for device, data in inventory.items():
    
    hostname_to_ip[device] = data["ip"]
    ip_occurrences[data["ip"]] = ip_occurrences.get(data["ip"], 0) + 1
    
    
    audit_result[device] = {
        "unauthorized_vlans": "No issues detected",
        "missing_vlans": "No issues detected",
        "duplicate_ip": "No issues detected"
        }
    
    if len(set(data["vlans"]) - approved_vlans) > 0:
        audit_result[device]["unauthorized_vlans"] = (
            f"The device has unauthorized VLANs: {set(data['vlans']) - approved_vlans}"
        )
        
    if len(required_vlans - set(data["vlans"])) > 0:
        audit_result[device]["missing_vlans"] = (
            f"The device is missing required VLANs: {required_vlans - set(data['vlans'])}"
        )

for ip, count in ip_occurrences.items():
    if count > 1:
        duplicate_ips.append((ip, count))
        
for ip, count in duplicate_ips:
    for device, device_ip in hostname_to_ip.items():
        if ip == device_ip:
            if ip not in duplicate_ip_hostnames:
                duplicate_ip_hostnames[ip] = []
            duplicate_ip_hostnames[ip].append(device)
            
            audit_result[device]["duplicate_ip"] = (
                f"The device has a duplicate management IP: {ip}"
            )

print("\t\t\tAudit by Device")
for device, data in audit_result.items():
    print("")
    print(f"- Device: {device}")
    for key, value in data.items():
        print(f"\t{key} -> {value}")
    
print("\n- Detailed list of duplicate IPs and the devices using them (ip -> device)")
for ip, hosts in duplicate_ip_hostnames.items():
    print(f"\t{ip} -> {hosts}")