---
id: dispatch-country
paths: ["manifest.py"]
---
The shipping directory defines destination countries as uppercase two-letter
codes. If build_manifest copies the caller's country code verbatim, flag the
assignment and explain that lowercase country codes miss the carrier lookup.
