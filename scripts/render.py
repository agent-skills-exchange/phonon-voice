# SPDX-License-Identifier: GPL-3.0-or-later
"""Offline Phonon file renderer. No services or playback. Assisted-by: Briar."""
import argparse
import hashlib
import importlib.metadata
import json
import math
from pathlib import Path
import re
import sys
import time
import wave


def validate_assets(config):
    root = Path(config['model_root']).resolve(strict=True)
    assets = config['assets']
    if not assets:
        raise ValueError('A reviewed model asset inventory is required')
    seen = set()
    for entry in assets:
        relative = Path(entry['name'])
        if relative.is_absolute() or '..' in relative.parts or str(relative) in seen:
            raise ValueError('Invalid or duplicate asset name')
        seen.add(str(relative))
        target = (root / relative).resolve(strict=True)
        if not target.is_relative_to(root) or not target.is_file():
            raise ValueError('Asset escapes model root or is not a file')
        expected = entry['sha256']
        if not re.fullmatch(r'[0-9a-f]{64}', expected):
            raise ValueError('Invalid asset SHA-256')
        with target.open('rb') as source:
            actual = hashlib.file_digest(source, 'sha256').hexdigest()
        if actual != expected:
            raise ValueError('Asset identity mismatch: ' + entry['name'])
    temperature = config.get('temperature', 0.3)
    if not isinstance(temperature, (int, float)) or not math.isfinite(temperature) or temperature < 0:
        raise ValueError('Invalid temperature')
    if config.get('voice', 'phonon_bryony') != 'phonon_bryony' or config.get('language', 'en-gb') != 'en-gb':
        raise ValueError('This evaluated adapter supports only stock British Bryony')
    return root


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, required=True)
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument('--text-file', type=Path)
    inputs.add_argument('--stdin', action='store_true')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    config = json.loads(args.config.read_text())
    root = validate_assets(config)
    if importlib.metadata.version('moonshine-voice') != config.get('sdk_version', '0.1.6'):
        raise ValueError('SDK identity mismatch')
    if config.get('sdk_version', '0.1.6') != '0.1.6':
        raise ValueError('This adapter is qualified only with SDK 0.1.6')
    text = args.text_file.read_text() if args.text_file else sys.stdin.read()
    if not text.strip():
        raise ValueError('Text is empty')
    if args.output.exists() or args.output.suffix.lower() != '.wav':
        raise ValueError('Output must be a new WAV path')
    import numpy as np
    from moonshine_voice import TextToSpeech
    tts = (TextToSpeech().language('en-gb').voice('phonon_bryony')
           .models_from(root, download=False)
           .options({'phonon_temperature': config.get('temperature', 0.3)}))
    tts.load()
    try:
        started = time.perf_counter()
        audio, rate = tts.synthesize(text, volume=1.0)
        elapsed = time.perf_counter() - started
    finally:
        tts.close()
    samples = np.asarray(audio, dtype=np.float32)
    if not len(samples) or not np.isfinite(samples).all() or rate <= 0:
        raise ValueError('Invalid generated samples')
    peak = float(np.max(np.abs(samples)))
    gain = min(1.0, 10 ** (-3 / 20) / peak) if peak else 1.0
    pcm = (np.clip(samples * gain, -1, 1) * 32767).astype('<i2')
    with args.output.open('xb') as output:
        with wave.open(output, 'wb') as writer:
            writer.setnchannels(1)
            writer.setsampwidth(2)
            writer.setframerate(rate)
            writer.writeframes(pcm.tobytes())
    print(json.dumps({'output': str(args.output), 'voice': 'phonon_bryony',
        'temperature': config.get('temperature', 0.3), 'seconds': len(samples) / rate,
        'sample_rate': rate, 'synthesis_seconds': elapsed, 'native_peak_abs': peak,
        'native_full_scale_samples': int((np.abs(samples) >= 1).sum()), 'pcm_gain': gain,
        'sha256': hashlib.sha256(args.output.read_bytes()).hexdigest()}), flush=True)


if __name__ == '__main__':
    main()
