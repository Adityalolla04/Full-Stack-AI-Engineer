# Networking Basics

[Back to DevOps](../README.md) · [Offline Python example](networking_basics.py)

## In plain language

A network moves data between endpoints. An IP address identifies a reachable interface, a port selects an application endpoint on that host, and DNS maps a human-readable name to an address. Routers move packets between networks; firewalls and other policies decide which traffic may pass. A browser request therefore depends on several layers, not just the destination server.

## How it works and where it helps

An application resolves a name, chooses a transport such as TCP or UDP, and sends data toward an address and port. Each network hop forwards traffic according to routes and policy. TCP adds an ordered connection with retransmission; UDP sends datagrams without that same delivery guarantee. TLS can protect application traffic in transit. These concepts help distinguish name-resolution errors, blocked ports, routing problems, and application failures.

Knowing the path is useful when diagnosing unreachable services, designing service boundaries, or deciding whether a dependency should be exposed. A local simulation is useful for learning address and route decisions without sending packets or changing network configuration.

## Trade-offs and failure modes

Opening more ports can improve reachability while increasing the attack surface. A service bound only to a loopback address is local; binding to every interface can expose it to other machines. DNS caching may delay changes, and a successful DNS lookup does not prove that the destination port or application is healthy. Firewalls, proxies, NAT, and TLS introduce separate points of failure. Avoid assuming that a ping result proves an application endpoint works.

## Practice

1. Draw the path from an application name to a local process, marking DNS, address, transport, port, and service.
2. Explain why resolving a name and successfully connecting to its service are different tests.
3. Compare a local-only listener with one reachable from another machine and list the policy questions each raises.
4. Change the simulated route in the adjacent example and predict which next hop it will choose.

## Offline example

The [Python simulation](networking_basics.py) uses a tiny in-memory name table and route table. It opens no sockets, performs no DNS lookup, and changes no host networking.
