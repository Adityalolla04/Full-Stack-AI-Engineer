"""Encode a synthetic value before placing it in an HTML text context."""

from html import escape


untrusted_text = '<b>sample & "preview"</b>'
encoded_text = escape(untrusted_text, quote=True)
assert "<b>" not in encoded_text
assert "&lt;b&gt;" in encoded_text
print("Encoded text is safe to insert as HTML text, not as script or CSS.")
