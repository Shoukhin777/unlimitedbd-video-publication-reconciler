# UnlimitedBD Video Publication Reconciler

Created and owned by Shoukhin.

Reconcile a trusted upload intent against observed provider receipts without replaying ambiguous uploads or exposing the wrong channel.

## Quick start

Python 3.10+; standard library only. Run the synthetic example:

```sh
python tool.py example.json
python -m unittest -v
```

## Example input

```json
{
  "intent": {
    "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
    "channel": "demo-channel",
    "request_id": "demo-1"
  },
  "receipts": [
    {
      "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
      "channel": "demo-channel",
      "request_id": "demo-1",
      "video_id": "demo-video",
      "visibility": "private"
    }
  ]
}
```

The JSON output is advisory; exit code 0 means the input was processed, not that the audit approved release. Evaluate the reported decision explicitly. Exit code 2 means invalid input.

## Scope and limitations

No provider API or upload capability. Receipt authenticity and exhaustive remote discovery must be established externally; unknown state is never permission to retry.

This standalone original community implementation has no production credentials, external API calls or private deployment data. It does not certify the private production system. All example identifiers and digests are synthetic.

## Search topics

#VideoPublishing #Idempotency #Reconciliation #ReleaseEngineering #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
