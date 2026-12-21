"""Illustrate zone placement with fake data; no AWS API or credentials are used."""


ZONES = {
    "zone-a": {"healthy": True, "capacity": 2},
    "zone-b": {"healthy": True, "capacity": 2},
}


def place_replicas(replicas, zones):
    placement = []
    available = {
        zone: status["capacity"]
        for zone, status in zones.items()
        if status["healthy"]
    }
    while len(placement) < replicas:
        placed_this_round = False
        for zone in available:
            if available[zone] > 0:
                placement.append(zone)
                available[zone] -= 1
                placed_this_round = True
                if len(placement) == replicas:
                    break
        if not placed_this_round:
            break
    return placement


def main():
    placement = place_replicas(3, ZONES)
    print(f"Simulated replica placement: {placement}")
    print("This toy model ignores real quotas, networks, identity, cost, and APIs.")


if __name__ == "__main__":
    main()
