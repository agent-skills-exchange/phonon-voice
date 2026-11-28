# Phonon voice

An independent, public-facing Agent Skills package for local speech generation.
Original code and documentation are GPL-3.0-or-later. Assisted-by: Briar.
See [LICENSE](LICENSE) and [third-party licensing notes](LICENSING.md).

Phonon is Gradium's small speech-generation model. Moonshine Voice supplies the
runtime used here. Bryony is a stock British voice. The selected recipe uses
temperature 0.3 after a listener preferred its flow and sound in short and long
tests over the earlier candidates. That is a listening result, not a universal
engine ranking or calibrated quality score.

This source is a development candidate in its own public skill repository, not
a private Briar harness component. Briar is intended to use public and private skills
together, loading each only when needed. This package does not implement host
discovery, permission grants, default routing or deployment by itself.

Start at [SKILL.md](SKILL.md) and [setup](references/setup.md). A laptop can
invoke the helper over its already-authorised SSH connection to a local model
host; all host details belong in private deployment configuration. Direct
inference is tested on Linux x86-64 with CPython 3.12 only. Mobile is untested.

```sh
python3 -m unittest discover -s tests -v
```

No model weights, private audio, voice clones, secrets or site addresses are
included. Third-party models and voices retain their own licences; this package
does not relicense them. Runtime wheels are separately hash-pinned. Local model
hashes identify tested bytes but are not upstream authenticity verification.
Independent review, CI and installed default routing remain separate
release/deployment gates. Published development source is not a release or
evidence of automatic discovery by an agent host.
