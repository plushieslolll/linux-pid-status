import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-pid-status.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_input_boundaries(self):
        self.check(['--ids'], 'Uid: 1000 0 0 1000\nGid: 1 2 3 4', 'Uid real=1000 effective=0 saved=0 fs=1000\nGid real=1 effective=2 saved=3 fs=4')
        result = subprocess.run(
            [sys.executable, SCRIPT, *['--ids']], input='Uid: 1',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')

    def test_json_lines(self):
        args = ['--jsonl', '--ids']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='Name: my job\nUid: 1 0 0 1',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'field': 'Name', 'value': 'my job'},
         {'field': 'Uid', 'real': 1, 'effective': 0, 'saved': 0, 'fs': 1}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check([], 'Name:\ttest\nUid: 456\nVmRSS: 1 kB', 'Name test\nVmRSS 1 kB')
        self.check([], 'Pid: 2', 'Pid 2')

if __name__ == '__main__':
    unittest.main()
