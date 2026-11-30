---
id: dispatch-service-code
name: Dispatch service code
paths: ["manifest.py"]
mode: error
report: platform
---
Check the manifest's service_code field. The carrier accepts the case-sensitive
literal "GROUND". Pass only when build_manifest emits "GROUND" and fail if it
emits a different value. Identify the actual emitted value in the explanation.
