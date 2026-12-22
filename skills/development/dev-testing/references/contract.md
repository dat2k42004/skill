# Verify the exchanged contract

- Locate the approved contract and supported producer and consumer versions for the API, event or message. Use independently maintained consumer examples and provider responses. Include a previous supported version.
- Check request and response serialization, required and optional fields, missing versus null, types, enum evolution, headers, status, error shape and retry semantics as applicable. Include invalid requests and strict readers.
- Exercise the provider against consumer expectations and the consumer against representative wire data. Include observable effects for repeats. Identify any unverified side. Schema validity alone cannot establish compatibility. Report breaks before changing fixtures or snapshots.

- For event delivery inject pre-commit failure, interruption before publication and lost confirmation or ACK. Try duplicates, reordered versions, poison messages and an old consumer on a new payload. Assert durable business effects per key, bounded retries, quarantine and progress independently of send count.
