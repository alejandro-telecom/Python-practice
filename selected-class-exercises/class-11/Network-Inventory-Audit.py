# Exercise of Class 11 — Network Inventory Audit
#
# Device inventory
# (hostname, management_ip, location, vlans) 

inventory = [
    ("R1", "192.168.1.1", "HQ", (10, 20, 30)),
    ("SW1", "192.168.1.2", "HQ", (10, 20, 40, 40)),
    ("SW2", "192.168.1.2", "Branch", (10, 50, 99)),
    ("R2", "192.168.1.4", "Branch", (10, 20, 50)),
    ("SW3", "192.168.1.5", "HQ", (10, 30, 60))
]

# Approved VLANs in the infrastructure
approved_vlans = {10, 20, 30, 40, 50}

# VLANs that must be present on all devices
required_vlans = {10, 20}

# Variables to use
total_devices = 0                      
ip_list = []
duplicate_ips = set()
seen_ips = set()
duplicate_ip_devices = []      
unauthorized_vlan_list = set()         
all_seen_vlans = set()
duplicate_vlans_same_host = []
device_unauthorized_vlan_relations = []
missing_required_vlans_list = []
hosts_to_check = set()
vlan_HQ = set()
vlan_BRANCH = set()

# Loop through the inventory
for hostname, management_ip, location, vlans in inventory:
    total_devices += 1     
    ip_list.append(management_ip)
    
    # VLANs across the entire inventory        
    for vlan in vlans:
        all_seen_vlans.add(vlan) 
    
    # Duplicate VLANs on same host
    seen_vlans = set()   
    for vlan in vlans:
        if vlan in seen_vlans:
            duplicate_vlans_same_host.append((vlan, hostname))
            hosts_to_check.add((hostname, 'duplicate VLAN/s on same host'))
        else:
            seen_vlans.add(vlan)
            
    # Missing required VLANs and the host they belong to   
    missing_vlans = required_vlans - set(vlans)
    if missing_vlans:
        missing_required_vlans_list.append((hostname, missing_vlans))
        hosts_to_check.add((hostname, f'Missing required VLANs: {missing_vlans}'))
        
    # Saving hostnames with unauthorized VLANs.    
    device_unauthorized_vlans = set(vlans) - approved_vlans
    if device_unauthorized_vlans:
        hosts_to_check.add((hostname, f'Unauthorized VLAN: {device_unauthorized_vlans}'))
        device_unauthorized_vlan_relations.append((hostname, device_unauthorized_vlans))
    
    # Listing unauthorized VLANs
    for vlanx in device_unauthorized_vlans:
        unauthorized_vlan_list.add(vlanx)
    
    # Distributing VLANs according to their location
    if location == "HQ":
        for vlan in vlans:
            vlan_HQ.add(vlan)
    else:
        for vlan in vlans:
            vlan_BRANCH.add(vlan)

# Approved VLANs in use
vlan_ok_in_use = all_seen_vlans & approved_vlans                  

# Approved VLANs not in use
approved_vlans_not_in_use = approved_vlans - all_seen_vlans
          
# Checking for repeated IPs and, if any, finding out which ones:
for ip in ip_list:
    if ip in seen_ips:
        duplicate_ips.add(ip)
    else:
        seen_ips.add(ip)

# Names of devices that have duplicate IPs associated with that IP
for duplicated in duplicate_ips:
    for hostname, management_ip, location, vlans in inventory:
        if duplicated == management_ip:
            duplicate_ip_devices.append((hostname, duplicated))
 
# Set operations with VLANs from locations
vlans_compartidas = vlan_HQ & vlan_BRANCH  
diff_HQ_BRANCH = vlan_HQ - vlan_BRANCH
diff_BRANCH_HQ = vlan_BRANCH - vlan_HQ 

print('\t\t\tREPORT') 
print(f"\nTotal devices: {total_devices}")  

print('\nIPs')
print(f'- There are {len(set(ip_list))} IP addresses:')
for ip in set(ip_list):
    print(f"\t{ip}")
print(f"- There are {len(seen_ips) - len(duplicate_ips)} non-duplicated IPs.")

if duplicate_ips:
    print(f"- Duplicate IPs: {duplicate_ips}")
    print("- Duplicate relationship (hostname, ip):")
    for hostname, ip in duplicate_ip_devices:
        print(f"\t{hostname}, {ip}")
else:
    print(f"- There are no duplicate IPs")
    
print('\nVLANs')  
print("- VLANs present in the inventory are:")
print(f"\t{all_seen_vlans}")
print('- Duplicate VLANs on the same host are (vlan, hostname):')
print(f'\t{duplicate_vlans_same_host}')
if device_unauthorized_vlan_relations:
    print("- Device-unauthorized VLAN relationship (only devices that have them):")
    for device, vlans in device_unauthorized_vlan_relations:
        print(f'\t  {device} → {vlans}')
if unauthorized_vlan_list:
    print('- Unauthorized VLANs are:')
    print(f'\t{unauthorized_vlan_list}')
else:
    print('- All VLANs are authorized')
if missing_required_vlans_list:
    print('- Missing required hostname-VLAN relationship:')
    print(f'\t{missing_required_vlans_list}')
else:
    print('- All hosts have the required VLANs')
if hosts_to_check:
    print('- Relationship (hostname to check, reason):')
    for hostname, reason in hosts_to_check:
        print(f'\t  {hostname} → {reason}')
else:
    print('- No devices to check')
print('- Approved VLANs in use are:')
print(f'\t{vlan_ok_in_use}')
if approved_vlans_not_in_use:
    print("- Approved VLANs not in use are:")
    print(f"\t{approved_vlans_not_in_use}")
else:
    print("- All approved VLANs are in use")
    
print("\nLocation")
print("- VLANs present in HQ are:")
print(f"\t{vlan_HQ}")
print("- VLANs present in Branch are:")
print(f"\t{vlan_BRANCH}")
print("- VLANs shared between HQ and Branch:")
print(f"\t{vlans_compartidas}")
print("- Difference HQ - Branch:")
print(f"\t{diff_HQ_BRANCH}")
print("- Difference Branch - HQ:")
print(f"\t{diff_BRANCH_HQ}")