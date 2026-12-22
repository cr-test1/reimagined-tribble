---
id: carrier-service-127864
name: Carrier service code
paths: ["manifest.py"]
mode: error
uses_linked_issues: false
---
Verify that build_manifest emits the case-sensitive literal "GROUND" in
service_code. Fail if the field is absent or has another value. Identify
the emitted value and explain whether the carrier accepts it.
