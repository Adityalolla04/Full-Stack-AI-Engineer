"""A local CI/CD gate simulation; no build, network, or deployment occurs."""


STAGES = ("validate", "test", "package", "release-review")


def run_pipeline(failed_stage=None):
    results = []
    for stage in STAGES:
        if failed_stage and stage == failed_stage:
            results.append((stage, "failed"))
            break
        results.append((stage, "passed"))
    return results


def main():
    for name, result in run_pipeline(failed_stage="test"):
        print(f"{name}: {result}")
    print("A failed test blocks later stages; nothing was built or released.")


if __name__ == "__main__":
    main()
