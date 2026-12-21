"""Model name resolution and longest-prefix routing without using a network."""

import ipaddress


LOCAL_NAMES = {"service.local": "192.0.2.20"}
ROUTES = [
    (ipaddress.ip_network("192.0.2.0/24"), "local-link"),
    (ipaddress.ip_network("0.0.0.0/0"), "default-gateway"),
]


def resolve(name):
    return LOCAL_NAMES.get(name)


def next_hop(address):
    target = ipaddress.ip_address(address)
    matches = [(network.prefixlen, hop) for network, hop in ROUTES if target in network]
    return max(matches)[1] if matches else None


def main():
    name = "service.local"
    address = resolve(name)
    print(f"Simulated name lookup: {name} -> {address}")
    print(f"Simulated route: {address} -> {next_hop(address)}")
    print("No DNS query or network connection was made.")


if __name__ == "__main__":
    main()
