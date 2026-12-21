# Message Queues

[Back to Backend](../README.md)

## What it is

A message queue lets one system component hand work or events to another without requiring both to complete at the same moment. A producer publishes a message and a consumer processes it later. Queues buffer bursts and separate availability, but do not make distributed work automatically reliable or exactly once.

## How it works

The producer sends a message with an identifier and useful context to a broker. A consumer receives it, performs work, and acknowledges success. If it fails before acknowledgment, redelivery may occur, so consumers are usually idempotent. Persistently failing work can be routed to a dead-letter queue for inspection and recovery.

## Why and when to use it

Queues smooth load and decouple request latency from slower follow-up work, but introduce eventual consistency, ordering choices, backpressure, retries, and operational work. A broker accepting a message does not mean it will be processed promptly. Define retention, retry limits, monitoring, schema evolution, and what the user sees before completion.

## Common failure modes

Duplicate delivery, poison messages, consumer crashes, growing backlogs, and incompatible message versions are typical problems. Acknowledging before work can lose a task; acknowledging after work can repeat an effect if the process crashes in between. Exactly-once effects usually require idempotency or coordination with the data store.

## Study Session API scenario

After a learner schedules a session, the API can publish a notification request rather than make the learner wait for email delivery. A consumer records the message identifier so redelivery does not duplicate the effect. Session creation can succeed while notification is delayed. The neighboring script models a queue and duplicate-safe consumer in memory.

## Practice steps

1. Choose one post-creation task that can be asynchronous and state what the user sees meanwhile.
2. Define its message identity, retry policy, and dead-letter handling.
3. Explain how a consumer prevents duplicate effects after redelivery.
4. Run the example and trace publish, retry, acknowledgment, and duplicate delivery.

## Offline teaching example

Read this guide, then run the neighboring [message_queues.py](message_queues.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
