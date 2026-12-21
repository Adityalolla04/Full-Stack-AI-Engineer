# API Versioning

[Back to Backend](../README.md)

## What it is

API versioning evolves a public contract while giving existing clients time to adapt. A version can appear in a URL, header, or another documented negotiation mechanism. Versioning is useful for a change that is not backward compatible; it should not require a new version for every additive field or internal refactor.

## How it works

The server identifies the requested contract version and translates the current internal model into the representation promised by that version. It may keep multiple serializers active while clients migrate. A deprecation policy communicates support dates and migration guidance, and telemetry shows who still depends on an older contract before removal.

## Why and when to use it

Explicit versions protect clients from surprise changes and permit gradual migration, but maintaining multiple representations increases tests and documentation work. One evolving contract is simpler when changes remain additive and clients ignore unknown fields. URL versions are visible and cache-friendly; header negotiation keeps version out of resource identity but can be less obvious.

## Common failure modes

Breaking a field type without a migration path, letting versions drift in business behavior, and removing an old version before clients move are common failures. A versioned API can still change undocumented semantics. Teams sometimes version trivial additions and support many nearly identical contracts without measuring usage or publishing a lifecycle policy.

## Study Session API scenario

The Study Session API originally returns duration in minutes. A newer client needs a different timing representation, and changing the existing field could break older mobile apps. The server can keep the old response while adding a newer representation, both mapped from one internal record. The neighboring script demonstrates serializers over fake data, not routing or deprecation machinery.

## Practice steps

1. Identify an additive change and a breaking change to a session response.
2. Choose where version appears and define how long old clients remain supported.
3. Design a migration notice and telemetry to know when retirement is safe.
4. Run the serializer example and compare shared data with both contracts.

## Offline teaching example

Read this guide, then run the neighboring [api_versioning.py](api_versioning.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
