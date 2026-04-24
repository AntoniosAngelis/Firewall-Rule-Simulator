rules = [
    {"src": "192.168.1.10", "dst": "10.0.0.5", "port": 22, "action": "ALLOW"},
    {"src": "any", "dst": "any", "port": 3389, "action": "DENY"}
]

request = {
    "src": input("Source IP: "),
    "dst": input("Destination IP: "),
    "port": int(input("Port: "))
}

access_granted = False

for rule in rules:
    if (rule["src"] == request["src"] or rule["src"] == "any") and \
            (rule["dst"] == request["dst"] or rule["dst"] == "any") and \
            (rule["port"] == request["port"]):

        if rule["action"] == "ALLOW":
            print("ACCESS GRANTED ✅")
        else:
            print("ACCESS DENIED ❌")

        access_granted = True
        break

if not access_granted:
    print("NO RULE MATCHED → ACCESS DENIED ❌")