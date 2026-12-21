"""Model a blue-green traffic pointer without deploying an application."""


class TrafficSwitch:
    def __init__(self):
        self.active = "blue"

    def switch_to(self, candidate, healthy):
        if candidate not in ("blue", "green"):
            raise ValueError("candidate must be a known environment")
        if not healthy:
            return False
        self.active = candidate
        return True


def main():
    traffic = TrafficSwitch()
    print(f"Before release: {traffic.active}")
    print(f"Green switch succeeded: {traffic.switch_to('green', healthy=True)}")
    print(f"After release: {traffic.active}")
    traffic.switch_to("blue", healthy=True)
    print(f"After simulated rollback: {traffic.active}")


if __name__ == "__main__":
    main()
