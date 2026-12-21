# Docker

[Back to DevOps](../README.md) · [Offline Dockerfile](docker_image.Dockerfile)

## In plain language

Docker packages an application and its filesystem into an image, then starts containers from that image. Containers share the host kernel while receiving isolated process, filesystem, and network views. An image is an immutable template; a container is a runtime instance with its own writable layer and lifecycle.

## How it works and where it helps

A Dockerfile describes image construction in ordered layers. A container runtime creates a process from the image and applies configuration such as environment, mounts, resource limits, and networking. Images make it easier to reproduce a development or test environment across machines and to deliver the same application artifact between stages.

Containers are useful for packaging services and tools with predictable dependencies. They are not virtual machines, and they do not automatically make an application secure or portable. Persistent data should live in an intentionally managed volume or external storage rather than an ephemeral container layer.

## Trade-offs and failure modes

Large images increase storage and transfer time; mutable tags make it harder to know exactly what was tested. Running as root, exposing unnecessary ports, and granting broad host mounts weaken isolation. A container can start while its application is unhealthy, so process state and service readiness are different signals. Image builds may also depend on a remote registry or package repository; an offline build requires every base image and dependency to already be available.

## Practice

1. Separate image contents from runtime configuration and persistent data for an application you know.
2. Explain why a container's writable layer is not a dependable backup.
3. Identify which build inputs would need to be cached before an offline image build.
4. Inspect the neighboring Dockerfile and describe why it can be built without pulling a base image, while not providing a runnable application.

## Offline example

The [Dockerfile](docker_image.Dockerfile) uses Docker's built-in empty base and metadata only. It demonstrates an image definition without downloading an image, running a container, or contacting a registry. It is intentionally not an application image.
