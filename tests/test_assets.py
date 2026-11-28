# SPDX-License-Identifier: GPL-3.0-or-later
import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('render', Path(__file__).parents[1] / 'scripts/render.py')
render = importlib.util.module_from_spec(spec)
spec.loader.exec_module(render)


class AssetTests(unittest.TestCase):
    def test_identity_and_failures(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            data = root / 'model'
            data.write_bytes(b'fixture')
            config = {'model_root': directory, 'assets': [
                {'name': 'model', 'sha256': hashlib.sha256(b'fixture').hexdigest()}]}
            self.assertEqual(render.validate_assets(config), root)
            for name, digest in [('../model', config['assets'][0]['sha256']),
                                 ('model', '0' * 64), ('model', 'not-a-hash')]:
                with self.assertRaises((ValueError, FileNotFoundError)):
                    render.validate_assets({'model_root': directory, 'assets': [{'name': name, 'sha256': digest}]})
            with self.assertRaises(ValueError):
                render.validate_assets({'model_root': directory, 'assets': []})
            config['temperature'] = float('nan')
            with self.assertRaises(ValueError):
                render.validate_assets(config)

    def test_symlink_escape(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            inside = root / 'inside'
            inside.mkdir()
            (root / 'outside').write_bytes(b'fixture')
            (inside / 'model').symlink_to(root / 'outside')
            with self.assertRaises(ValueError):
                render.validate_assets({'model_root': str(inside), 'assets': [
                    {'name': 'model', 'sha256': hashlib.sha256(b'fixture').hexdigest()}]})


if __name__ == '__main__':
    unittest.main()
