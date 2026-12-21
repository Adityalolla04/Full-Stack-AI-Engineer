# Blob Storage

[Back to HLD](../README.md) · [Runnable example](blob_storage.py)

## Concept

Blob or object storage keeps large, opaque byte sequences addressed by object keys, usually with metadata and durability managed by the storage service. Applications store the object's key and domain metadata in a database rather than treating the object store as a local POSIX filesystem. Objects are commonly immutable or replaced as whole versions rather than updated in place.

## When it helps

Use object storage for documents, images, backups, media, and other large files whose access pattern is upload, download, or streaming. It scales capacity independently from transactional metadata and can integrate with CDN delivery. It is not a good fit for frequent partial updates, relational queries over file contents, or operations that need a transaction spanning object bytes and database rows.

## Design decisions and trade-offs

Choose key naming, bucket/container boundaries, private access policy, encryption, upload size limits, retention, versioning, and lifecycle rules. A signed upload URL reduces application-server bandwidth but needs short expiry and a server-side completion check. Multipart upload helps large files but creates incomplete uploads to clean up. Deletion must coordinate metadata, object versions, replicas, and legal-retention requirements.

## Failure modes

Uploading bytes and failing before the metadata row is committed leaves an orphan; creating a row first can leave a broken reference if upload fails. Public ACL mistakes expose private files. A successful upload response does not imply the document is safe or fully processed. Lost cleanup jobs, expired signed URLs, and partial multipart uploads consume storage or frustrate users.

## Example: private document upload

A learner uploads PDF bytes directly to a private object bucket using a short-lived signed URL. The application verifies the completed object, scans it, and then records its key, owner, size, and processing state in the database. Downloads first check document permissions and issue a short-lived read URL; a cleanup task removes abandoned uploads.

## Practice prompts

Trace upload and download, including authorization and the order of metadata writes. How will the system detect orphan objects, limit file size, and clean up incomplete multipart uploads without deleting a valid version?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/object-storage). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
