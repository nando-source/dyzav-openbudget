import unittest
from audit import audit, number

class AuditTests(unittest.TestCase):
    def rules(self, **kwargs):
        return [x['rule'] for x in audit({'id':'test', **kwargs})['flags']]
    def test_clean(self):
        self.assertEqual(self.rules(budget='100', committed='90', paid='50', physical_percent='50'), [])
    def test_overruns(self):
        self.assertIn('paid_above_budget', self.rules(budget='100', committed='90', paid='101', physical_percent='100'))
        self.assertIn('commitment_above_budget', self.rules(budget='100', committed='101', paid='1', physical_percent='1'))
        self.assertIn('paid_above_commitment', self.rules(budget='100', committed='10', paid='11', physical_percent='11'))
    def test_missing(self):
        self.assertEqual(self.rules(), ['missing_field']*4)
    def test_gap(self):
        self.assertIn('progress_gap', self.rules(budget='100', committed='90', paid='80', physical_percent='35'))
    def test_invalid(self):
        for x in ['NaN','Infinity','-1',True,0.1]:
            with self.assertRaises(ValueError): number(x)
        with self.assertRaises(ValueError): self.rules(physical_percent='101')
    def test_zero_budget(self):
        self.assertIn('paid_above_budget', self.rules(budget='0', committed='1', paid='1', physical_percent='0'))
