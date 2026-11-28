# Phonon voice

Generate speech locally with Phonon through Moonshine Voice. This independent
[Agent Skills](https://agentskills.io) package provides instructions and a
command-line helper for producing WAV files from text.

No cloud speech API or personal voice cloning is needed. Once the runtime and
models are provisioned, generation runs offline with model downloads disabled.

## The technology

Phonon is Gradium's small speech-generation model. Moonshine Voice supplies the
runtime used here. Bryony is a stock British voice, not a clone of a person's
private recording. This package generates speech (TTS); it does not transcribe
recordings (STT).

## Tested voice settings

| Setting | Evaluated value |
| --- | --- |
| Runtime | Moonshine Voice 0.1.6 |
| Model | Phonon |
| Stock voice | Bryony (`phonon_bryony`) |
| Language | British English (`en-gb`) |
| Temperature | Explicitly set to `0.3` |
| Volume | Native `1.0` |

These settings were selected through repeated listening tests. Earlier samples
sounded mechanical; the accepted recipe improved flow and reduced perceived
artefacts. Both short and long samples, including a roughly 70-second talk,
were accepted by the listener. This is a listening result, not a universal
engine ranking or a calibrated quality score. Sampling can vary between runs.

Inference was tested on Linux x86-64 with CPython 3.12. A laptop can control an
authorised model host over SSH and retrieve the audio; that is remote control
of local inference, not a cloud speech service. Mobile use is untested.

## Getting started

1. Follow [setup](references/setup.md) to provision the isolated runtime and
   models, retain upstream licences, and create a private configuration with
   the required asset hashes. The setup example is not a complete inventory.
2. Read [SKILL.md](SKILL.md) for the agent instructions and operating limits.
3. Run the helper using the provisioned inference environment:

```sh
/path/to/inference/python scripts/render.py --config /private/voice.json \
  --text-file /private/talk.txt --output /private/talk.wav
```

The helper checks configured model assets against their SHA-256 hashes before
generation. It does not install dependencies, download models, play audio,
send files or start a service. Keep host addresses, credentials, configuration
and generated private audio outside this repository.

## Using the skill with Briar

The public skills collection is part of the Briar harness, alongside its
private skills and related information. This reusable voice skill lives here,
not in the private harness, and can also be used independently of Briar.

Load skills only when needed. Discovery, permissions, deployment and default
voice routing are configured separately by the host; installing or reading
this package does not change them. Private deployment details and personal
voice references stay private.

## Validation and limits

Run the asset-validation tests without loading the inference model:

```sh
python3 -m unittest discover -s tests -v
```

Asset tests and GitHub CI passed for the merged implementation. Tests check
asset handling, not how human a voice sounds. Listen to names, numbers, short
answers and longer passages; transcription checks alone cannot judge naturalness.

Runtime wheels are separately hash-pinned. Local model hashes identify tested
bytes but do not authenticate an upstream release. Published source is not a
package release, an installed default or proof of automatic host discovery.
Host installation and review requirements still apply.

## Licensing

Original code and documentation are **GPL-3.0-or-later**; see [LICENSE](LICENSE).
Third-party runtime, models and voices retain their own licences, explained in
[LICENSING.md](LICENSING.md). No model weights, private audio, voice clones,
secrets or site addresses are included or relicensed by this package.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contributions.

Assisted-by: Briar.
