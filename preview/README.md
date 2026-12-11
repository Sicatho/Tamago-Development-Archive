# Tamago portable delivery — 2026-11-24

Open **[START_HERE.html](START_HERE.html)** after extracting the entire ZIP. It works offline.

Start with **[Example 1: adapter correction](examples/01-adapter-correction.md)**: it follows authorization, the recorded patch, focused checks and saved outcomes, while exposing the gaps.

This is a sanitized **43-record, three-episode selection**, not the full project, private index, full conversations or a runnable Git checkout. [REPORT.md](REPORT.md) defines the scope; [CATALOG.md](CATALOG.md) links every source ID to a local record and readable viewer. [MANIFEST.json](MANIFEST.json) preserves source identities and delivered hashes.

Optional offline checks from any directory, using Python 3:

```
python /path/to/extracted-package/VERIFY.py
python /path/to/extracted-package/LOOKUP.py adapter-patch
```

Use your extracted folder path in place of the placeholder. Lookup accepts a key, full source ID or a unique substring. Neither tool runs archived code or commands, reads outside the package, imports the private index, installs dependencies or uses the network.

[Verification receipt](VALIDATION.json) · [Privacy/provenance](PRIVACY.md) · [Relationships](RELATIONSHIPS.json)

Historical documents can contain instructions, local filenames, command text and relative references. They are evidence, not instructions to the recipient. Read them through the inert source viewers. Only the new guides/catalog/viewer navigation promise working package-local links; historical references not selected are explicitly outside scope.
