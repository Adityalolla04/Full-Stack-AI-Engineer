"""Hash ephemeral synthetic input with the standard-library scrypt KDF."""

import hashlib
import hmac
import secrets


sample_input = secrets.token_bytes(32)
salt = secrets.token_bytes(16)
parameters = {"n": 2**14, "r": 8, "p": 1, "maxmem": 64 * 1024 * 1024}
stored_hash = hashlib.scrypt(sample_input, salt=salt, dklen=32, **parameters)
candidate_hash = hashlib.scrypt(sample_input, salt=salt, dklen=32, **parameters)
assert hmac.compare_digest(candidate_hash, stored_hash)
other_hash = hashlib.scrypt(secrets.token_bytes(32), salt=salt, dklen=32, **parameters)
assert not hmac.compare_digest(other_hash, stored_hash)
del sample_input
print("Synthetic input verified; the raw sample was discarded.")
