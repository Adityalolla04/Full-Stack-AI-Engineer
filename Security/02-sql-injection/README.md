# SQL Injection

[Back to Security](../README.md) | [Adjacent local example: sql_injection.py](sql_injection.py)

## Explanation

SQL injection occurs when data supplied by a caller is interpreted as part of a database command. Parameterized queries keep command structure separate from values so that input is treated as data. Parameters generally cannot stand in for identifiers such as table or column names; those require fixed choices or a strict allowlist.

## Threat model

An attacker can influence a search term, identifier, or other value that reaches a database operation. The affected assets include records, account boundaries, and database availability; the impact depends heavily on the database identity and the operation exposed.

## Defensive approach

Use the database driver or ORM parameter-binding API for every value, validate and allowlist dynamic identifiers, and give the application database role only the permissions it needs. Keep error details out of client responses and test query behavior with synthetic data. The example uses an in-memory SQLite database and a bound value.

## Trade-offs

Binding values is widely supported and usually straightforward, but it does not replace authorization, input constraints, or careful handling of dynamic sort fields. Query builders and ORMs reduce some risks but raw SQL fragments can reintroduce them. Least privilege limits impact but does not prevent injection.

## Failure modes

String concatenation or interpolation can mix data with query syntax. Escaping by hand is fragile across database dialects, encodings, and query contexts. A parameterized lookup can still disclose unauthorized rows if the application omits ownership checks or runs with an unnecessarily powerful database account.

## Safe practice steps

1. Run the linked example and trace how the placeholder and value tuple are passed separately.
2. In a local disposable database, add a second benign fixture and test normal, empty, long, and wrong-type values.
3. Review each query-building path, including sorting and filtering, and verify authorization independently of parameter binding.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
