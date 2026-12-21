"""Create a client TLS context with certificate and hostname checks enabled."""

import ssl

context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
context.minimum_version = ssl.TLSVersion.TLSv1_2
assert context.check_hostname
assert context.verify_mode == ssl.CERT_REQUIRED
assert context.minimum_version >= ssl.TLSVersion.TLSv1_2
print("TLS context requires trusted certificates and matching hostnames.")
