# Auto Scaling

[Back to DevOps](../README.md) · [Offline Python example](auto_scaling.py)

## In plain language

Auto scaling adjusts the number or size of running resources in response to demand or policy. A scaling controller observes signals such as request load, queue depth, or resource utilization and compares them with targets and limits. It then requests a change in capacity.

## How it works and where it helps

Policies define minimum and maximum capacity, evaluation windows, thresholds, and cooldown behavior. Horizontal scaling adds or removes instances; vertical scaling changes resources allocated to an instance. Good scaling signals measure a bottleneck that additional capacity can actually relieve. A readiness check and graceful draining help new and departing instances participate safely.

Scaling can handle variable demand and reduce manual intervention. It works best for workloads that can add capacity predictably, such as stateless web workers or independent queue consumers. It is not a substitute for fixing inefficient code or setting a realistic baseline capacity.

## Trade-offs and failure modes

Reactive scaling has delay: metrics must rise, a decision must be made, and capacity must start before it can serve work. Noisy metrics can cause oscillation and cost spikes. Scaling out may worsen a saturated database or third-party dependency. Too-low maximums cap availability; too-high maximums can exhaust quotas or budgets. Scale-in can interrupt work if draining and shutdown are not graceful.

## Practice

1. Run the local policy with both low and high demand and compare the selected capacity.
2. Explain why a metric should reflect the actual bottleneck rather than a convenient number.
3. Choose a cooldown and minimum capacity for a service with slow startup.
4. Describe how you would test scale-in without discarding in-flight work.

## Offline example

The [Python simulation](auto_scaling.py) applies a basic utilization threshold and min/max limits to fake measurements. It performs no scaling action, starts no resources, and contacts no cloud service.
