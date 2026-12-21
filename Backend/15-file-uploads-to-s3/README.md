# File Uploads to S3

[Back to Backend](../README.md)

## What it is

Object storage such as Amazon S3 stores file-like objects under keys in buckets rather than as relational rows. Applications often keep object metadata and ownership in a database while storing bytes separately. Upload design covers authorization, size and type policy, naming, content inspection, access control, and lifecycle as well as storage calls.

## How it works

A server may accept a bounded upload and forward it, or authorize a client to upload directly using a short-lived, narrowly scoped presigned request. The application checks ownership, chooses a safe key, and records metadata after successful storage. Downloads are separately authorized, while lifecycle policies expire temporary objects or retain them according to policy.

## Why and when to use it

Direct upload reduces application bandwidth for large files but introduces a short-lived authorization URL and multi-step completion. Proxying gives more inspection control but consumes server resources. Object storage scales bytes, yet database metadata and storage are not one transaction. Consider size, scanning, encryption, privacy, retention, cost, and accidental public access.

## Common failure modes

Never trust client filenames, content types, or ownership claims. Oversized files, misleading types, path-like names, interrupted transfers, public policies, leaked upload URLs, and orphaned objects are frequent risks. An extension does not prove content safety. Production uploads need authorization, limits, inspection as appropriate, safe download headers, storage review, and abandoned-object cleanup.

## Study Session API scenario

A learner may attach a worksheet to a private Study Session. The API checks ownership, enforces size and type policy, stores bytes under a server-selected private key, and records metadata. Download repeats the ownership check rather than trusting a filename. The neighboring script uses fake bytes and an in-memory store only: no credentials, S3 client, filesystem write, antivirus inspection, or production controls.

## Practice steps

1. Map upload and download steps, including ownership checks and metadata writes.
2. Choose a size limit, accepted content policy, access model, and cleanup plan.
3. Compare presigned direct upload with server proxying and state what each authorizes.
4. Run the fake store and identify the real storage, scanning, and security controls it omits.

## Offline teaching example

Read this guide, then run the neighboring [file_uploads_to_s3.py](file_uploads_to_s3.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
