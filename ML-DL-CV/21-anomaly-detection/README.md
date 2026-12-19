# Anomaly Detection

[ML-DL-CV overview](../README.md)

## In simple terms

Anomaly detection ranks observations by how unusual they are compared with a reference population. An anomaly score is not a diagnosis: unusual behavior may be valid, and harmful failures may look ordinary.

## Core ideas

- Fit the baseline distribution using representative normal training data.
- Convert unusualness into a score, then choose a decision threshold.
- Use labeled validation examples to measure the missed-anomaly and false-alarm tradeoff.

## Real-world example

For equipment monitoring, score sensor readings to flag a machine for inspection. Validate the threshold against known failures and normal operating variation before alerting operators.

## Runnable Python example

Run [anomaly_detection.py](anomaly_detection.py) from the repository root:

```bash
python ML-DL-CV/21-anomaly-detection/anomaly_detection.py
```

The script fits a diagonal Gaussian model on synthetic normal readings and selects a threshold using labeled validation data.

## Check your understanding

Explain why the training sample should represent normal operation and how changing the threshold affects missed failures and false alarms.
