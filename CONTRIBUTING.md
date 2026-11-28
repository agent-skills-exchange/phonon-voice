# Contributing

Keep this a standalone optional Agent Skills package. Do not introduce a Briar
service dependency, automatic model download, personal voice clone or cloud
speech fallback. Keep machine configuration, private audio and credentials out
of source. Preserve upstream software/model/voice licences.

Use GPL-3.0-or-later for original contributions and `Assisted-by: Briar` where
appropriate. Validate the Agent Skills format and companion dependency schema,
keep lockfile hashes current and run:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

Material changes retain static SkillSpector checks and risk-appropriate
independent review/CI before release or installation. Describe tested runtimes,
observed behaviour and untested capabilities. Listening acceptance, ASR output
and fixture tests answer different questions; do not present them as equivalent.

Assisted-by: Briar.
