"""Pure in-memory toy model. Not a real product, not production logic or an audit result."""
import threading, unittest
class FakeRefundLedger:
    def __init__(self,total):
        self.total=total; self.refunds={}; self.lock=threading.Lock()
    def refund(self,key,amount):
        with self.lock:
            if key in self.refunds:
                return self.refunds[key]==amount
            if amount<=0 or sum(self.refunds.values())+amount>self.total:return False
            self.refunds[key]=amount
            return True
class SyntheticInvariants(unittest.TestCase):
    def test_duplicates(self):
        ledger=FakeRefundLedger(100)
        self.assertTrue(ledger.refund('fixture',30))
        self.assertTrue(ledger.refund('fixture',30))
        self.assertFalse(ledger.refund('fixture',31))
        self.assertEqual(sum(ledger.refunds.values()),30)
    def test_concurrent_bounded_refund(self):
        ledger=FakeRefundLedger(100)
        threads=[threading.Thread(target=ledger.refund,args=(str(i),60)) for i in range(2)]
        for t in threads:t.start()
        for t in threads:t.join()
        self.assertEqual(sum(ledger.refunds.values()),60)
if __name__=='__main__':unittest.main()
