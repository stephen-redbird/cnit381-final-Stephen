import requests
import urllib3

urllib3.disable_warnings()  # the switch uses a self-signed certificate

SWITCH = "192.168.100.4"          # Switch1 management IP (Vlan1)
USER = "cisco"                    # privilege-15 local user
PASSWORD = "cisco"

url = f"https://{SWITCH}/restconf/data/ietf-interfaces:interfaces"
headers = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json",
}

response = requests.get(url, auth=(USER, PASSWORD), headers=headers, verify=False)
print(response)          # expect <Response [200]>
print(response.text)     # interface JSON
