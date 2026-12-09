# RESTCONF (Part 2) - Switch1, 192.168.100.4

## 1. Enable RESTCONF on the switch (console or SSH)
```
username cisco privilege 15 secret cisco
restconf
ip http secure-server
ip http authentication local
```

## 2. GET in Postman
GET https://192.168.100.4/restconf/data/ietf-interfaces:interfaces
- Auth: Basic (cisco / cisco)
- Headers: Accept and Content-Type = application/yang-data+json
- Turn off "SSL certificate verification" in Postman settings (self-signed cert).

## 3. PUT in Postman (creates a loopback, expect 201 Created)
PUT https://192.168.100.4/restconf/data/ietf-interfaces:interfaces/interface=Loopback1
- Same auth and headers as the GET
- Body (raw JSON): contents of loopback1-put.json. Replace TEAMNAME with your team name.
- Verify on the switch: `show ip interface brief | include Loopback1`

## 4. GET in Python
```
pip3 install requests
python3 restconf-get.py
```
Prints `<Response [200]>` and the interface JSON.
