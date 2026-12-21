# WebSockets

[Back to Backend](../README.md)

## What it is

WebSockets provide a persistent, bidirectional connection between a client and server after an HTTP-based handshake. Either side can send messages over the open connection, useful when updates should arrive without repeated polling. Server-sent events or ordinary polling may be simpler if updates flow only from server to client or are infrequent.

## How it works

The client requests an upgrade, the server accepts it, and both exchange messages until one side closes. The application defines message types, authentication, room membership, heartbeat, and reconnect behavior. A multi-instance service must route messages to the instance holding the connection or use shared pub/sub so connected clients receive events consistently.

## Why and when to use it

Persistent connections can reduce update latency and repeated-request overhead, but consume resources and complicate balancing, authorization changes, deployments, and mobile interruptions. Backpressure and ordering matter when clients process updates slowly. Choose WebSockets for genuine two-way interaction or latency needs, not just because a screen appears live.

## Common failure modes

Problems include unauthenticated connections, failing to recheck authorization after permission changes, stale room membership, ignored slow consumers, and assumptions that connections never drop. Reconnects can duplicate or miss events unless sequence information or a state refresh is used. Broadcast loops need limits so one noisy connection cannot overwhelm service.

## Study Session API scenario

In a group Study Session, connected learners may see attendance and shared timer updates quickly. Each connection is authorized for its group; a reconnecting learner refreshes current state before applying newer events. The neighboring script models a room and broadcast in memory. It does not open a socket, perform a handshake, authenticate users, or scale across servers.

## Practice steps

1. Choose WebSockets, server-sent events, or polling for a group timer and justify it.
2. Define message types and identify which client may send each one.
3. Plan for reconnects, duplicate events, slow clients, and permission changes.
4. Run the room simulation and observe which clients receive broadcasts.

## Offline teaching example

Read this guide, then run the neighboring [websockets.py](websockets.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
