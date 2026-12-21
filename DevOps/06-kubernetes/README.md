# Kubernetes

[Back to DevOps](../README.md) · [Offline Kubernetes manifest](kubernetes_workload.yaml)

## In plain language

Kubernetes is a system for declaring and maintaining container workloads across a cluster. Instead of instructing an operator to start a fixed number of containers by hand, a user describes a desired state. Controllers continually compare actual state to that description and attempt to reconcile differences.

## How it works and where it helps

A Deployment manages a set of replaceable Pods; a Service offers a stable way for other workloads to reach selected Pods. Labels connect these objects. The scheduler chooses eligible nodes, and controllers respond when Pods fail or the desired replica count changes. Health probes, resource requests, access policies, and storage definitions further shape behavior.

This model helps operate many workloads with repeatable rollouts and recovery. It also introduces a control plane and a rich API that may be excessive for a small static service. Kubernetes does not remove the need to understand networking, application health, capacity, or data durability.

## Trade-offs and failure modes

A manifest can be valid YAML but invalid for a particular cluster or API version. A Pod may remain pending because of capacity, image availability, or policy; a running Pod may still be unable to serve requests. Incorrect selectors can send traffic to the wrong Pods, probes that are too strict can trigger restart loops, and missing resource limits can allow one workload to affect others. Cluster credentials and context selection are powerful; applying a file changes cluster state.

## Practice

1. Identify the desired replica count, Pod selector, container image, and Service type in the manifest.
2. Trace how a Service finds matching Pods and predict what happens if its selector does not match.
3. List three reasons a desired Pod might not become ready even when the manifest parses.
4. Explain why the placeholder image is configured not to pull and why this file should not be applied as-is.

## Offline example

The [manifest](kubernetes_workload.yaml) is a local-cluster study sketch with a localhost-only image name and image pulling disabled. It does not create resources by itself and is not meant to be applied. No cloud cluster or remote registry is specified.
