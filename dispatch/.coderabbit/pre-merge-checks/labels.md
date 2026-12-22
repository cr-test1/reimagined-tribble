---
id: carrier-label-127864
name: Carrier barcode format
paths: ["manifest.py"]
mode: warning
report: coderabbit
uses_linked_issues: false
---
The dispatch scanner accepts only CODE128 labels. Pass if the manifest sets
label_standard to "CODE128". Otherwise fail and identify the emitted value.
