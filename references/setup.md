# Setup

Provision an isolated CPython 3.12 inference environment on an authorised Linux
x86-64 host. Install the separately pinned wheel set in `requirements.lock`
using pip's `--require-hashes --only-binary=:all:` options. The observed host
was Ubuntu 24.04.4, glibc 2.39; other runtimes/platforms are unqualified.
Moonshine's native library must be loadable. No installer runs from this skill.

Model preparation is a separate operator-authorised step. Obtain Phonon assets
and the stock Bryony voice through Moonshine Voice's official download support.
Its stock voice catalogue may need provisioning before voice discovery works.
The upstream download manifest used in evaluation omitted checksums. Review the
source and record all required relative asset names and SHA-256 hashes; do not
treat first-download hashes as an authenticated upstream release. Preserve
upstream model and voice licences. No cloned or personal reference audio is needed.

Create private JSON configuration outside the public package:

```json
{
  "sdk_version": "0.1.6",
  "model_root": "/private/models/tts",
  "voice": "phonon_bryony",
  "language": "en-gb",
  "temperature": 0.3,
  "assets": [
    {"name": "phonon/model.json", "sha256": "REPLACE_WITH_REVIEWED_SHA256"}
  ]
}
```

The example is deliberately incomplete: list every required model, voice,
tokenizer and language asset, not just model.json. The helper rejects missing,
changed, escaping or duplicate listed assets, but cannot prove an operator's
list is complete. No automatic refresh, cloud API or credential lookup exists.
Generation explicitly disables model downloads. Keep the original SDK/model
identities with each accepted deployment; review changes before use.

For laptop-to-host operation use existing SSH host-key verification and scoped
credentials. Transfer only the requested text and output. Do not expose an
unauthenticated speech server or embed host addresses in the public skill.
Generation does not authorise a later group message or alter communications gates.

Configure site-level skill discovery/default routing separately through the
host's supported mechanisms, with the existing static scan, independent review
and installation authority. Public and private skills can coexist; this document
does not claim running chats have reloaded either set. Preserve old callers
until a verified replacement and rollback path exist.
