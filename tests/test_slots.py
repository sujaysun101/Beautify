
import unittest,sys; sys.path.insert(0,"tools")
from slots import Slot, conflicts, is_free
S=[Slot("2027-01-05",540,600),Slot("2027-01-05",570,630),Slot("2027-01-06",540,600)]
class T(unittest.TestCase):
 def test_conflicts(self): self.assertEqual(conflicts(S),[(0,1)])
 def test_free(self):
  self.assertTrue(is_free(S,Slot("2027-01-05",660,720))); self.assertFalse(is_free(S,Slot("2027-01-05",550,560)))
if __name__=="__main__": unittest.main()
