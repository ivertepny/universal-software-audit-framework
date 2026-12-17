import csv,importlib.util,pathlib,tempfile,unittest
spec=importlib.util.spec_from_file_location('audit',pathlib.Path(__file__).resolve().parents[1]/'tools/audit.py')
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
class FrameworkTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.file=pathlib.Path(self.temp.name)/'ledger.csv'
        audit.init_ledger(self.file,['synthetic-test-component'],'local-source')
    def rows(self):
        with self.file.open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f))
    def write(self,rows):
        with self.file.open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=audit.FIELDS);w.writeheader();w.writerows(rows)
    def test_catalog(self): self.assertEqual(len(audit.catalog()),665)
    def test_empty_audit_truthful(self):
        r=audit.validate(self.file);self.assertTrue(r['valid']);self.assertEqual(r['instance_counts']['NOT TESTED'],665);self.assertEqual(r['verified_pass_pct'],0)
    def test_missing_control(self):
        self.write(self.rows()[1:]);self.assertFalse(audit.validate(self.file)['valid'])
    def test_pass_requires_evidence(self):
        rows=self.rows();rows[0]['status']='PASS';self.write(rows);self.assertFalse(audit.validate(self.file)['valid'])
    def test_fail_requires_finding(self):
        rows=self.rows();rows[0].update(status='FAIL',flow='synthetic',method='example',acceptance='example',evidence='example');self.write(rows); self.assertFalse(audit.validate(self.file)['valid'])
    def test_duplicate_instance(self):
        rows=self.rows();self.write(rows+[rows[0]]);self.assertFalse(audit.validate(self.file)['valid'])
    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):audit.init_ledger(self.file,['other'],'local-source')
if __name__=='__main__':unittest.main()
