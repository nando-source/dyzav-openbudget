import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from audit import audit_dataset, main


class DatasetTests(unittest.TestCase):
    def test_valid_and_missing_not_zero(self):
        result = audit_dataset({'synthetic': True, 'records': [{'id': 'a'}]})
        self.assertEqual(len(result), 1)
        self.assertEqual(len(result[0]['flags']), 4)

    def test_empty(self):
        self.assertEqual(audit_dataset({'synthetic': True, 'records': []}), [])

    def test_reject_non_synthetic(self):
        for value in (None, [], {}, {'synthetic': 1}, {'synthetic': False}):
            with self.subTest(value=value), self.assertRaises(ValueError):
                audit_dataset(value)

    def test_reject_bad_records(self):
        for records in (None, {}, [0], [{}], [{'id': ''}], [{'id': ' '}], [{'id': 1}], [{'id': 'a'}, {'id': 'a'}]):
            with self.subTest(records=records), self.assertRaises(ValueError):
                audit_dataset({'synthetic': True, 'records': records})

    def test_invalid_amount_identifies_index(self):
        with self.assertRaisesRegex(ValueError, r'records\[1\]'):
            audit_dataset({'synthetic': True, 'records': [{'id': 'a'}, {'id': 'b', 'paid': -1}]})

    def run_cli(self, raw):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'input.json'
            path.write_text(raw, encoding='utf-8')
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = main([str(path)])
            return code, out.getvalue(), err.getvalue()

    def test_cli_success(self):
        code, out, err = self.run_cli('{"synthetic":true,"records":[{"id":"a"}]}')
        self.assertEqual((code, err), (0, ''))
        self.assertEqual(json.loads(out)[0]['id'], 'a')

    def test_cli_reject_duplicate_keys_and_malformed_json(self):
        for raw in ('{"synthetic":false,"synthetic":true,"records":[]}', '{'):
            with self.subTest(raw=raw):
                code, out, err = self.run_cli(raw)
                self.assertEqual((code, out), (2, ''))
                self.assertIn('Error:', err)

    def test_cli_no_partial_results(self):
        code, out, err = self.run_cli('{"synthetic":true,"records":[{"id":"a"},{"id":"b","paid":-1}]}')
        self.assertEqual((code, out), (2, ''))
        self.assertIn('records[1]', err)

    def test_cli_usage(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main([]), 2)
