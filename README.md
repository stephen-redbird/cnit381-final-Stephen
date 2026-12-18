# cnit381-final-Stephen
team members: Stephen Redbird
This repo is for a project that intends to test just how much of network configuration can be automated.  This includes automatic configuration over ssh and utilizing restconf services to administer devices using http traffic. The project also includes the automatic review of all commits to this repo from any local gits, with a human responsible for taking the automatic review into account and approving or denying the commit.
How to run the playbooks:
*running these commands is easiest if you first navigate to the directory that are held.*
01_verify_connectivity.yml - ansible playbook 01_verify_connectivity.yml
// this command is used to ensure that you have connectivity to each device you want to connect to/configure and tells you what version its software currently is.

02_base_config.yml - ansible playbook 02_base_config.yml
// handles most basic configurations. Sets hostnames, sets login banners, assigns descriptions and ip addresses to every port that will be used in the project, and assigns a default gateway to the switches.

03_eigrp_config.yml - ansible playbook 03_eigrp_config.yml
// configures EIGRP for each router and creates their loopbacks

04_vlan_config.yml - ansible playbook 04_vlan_config.yml
// creates vlan 10 – data, 20 – voice, 30 – management on both switches and configures the necessary ports as trunk ports.

05_services_config.yml - ansible playbook 05_services_config.yml
// configures ntp and logging services on the devices

06_backup_config.yml - ansible playbook 06_backup_config.yml
// grabs the running-configs from each device and saves it to a file that can be used to restore any of the devices to their current state.

Restconf-get.py - python3 restconf-get.py 
// scrapes the current interface configurations and presents them on the screen for you to review.

Loopback1-put.json - curl -k -i -u cisco:cisco -X PUT -H "Content-Type: application/yang-data+json" -H "Accept: application/yang-data+json" -d @restconf/loopback1-put.json https://192.168.100.4/restconf/data/ietf-interfaces:interfaces/interface=Loopback1
//is used to create a loopback on SW1 using at /32 address.

config-pipeline - start docker, commit changes
// automatically audits new git commits to check them for duplicate and incorrect ips.
