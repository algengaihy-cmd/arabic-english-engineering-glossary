import unittest
from glossary import translate, search, entries
class T(unittest.TestCase):
 def test_translate(self): self.assertEqual(translate('groundwater'),'المياه الجوفية')
 def test_reverse(self): self.assertEqual(translate('المياه الجوفية'),'groundwater')
 def test_search(self): self.assertTrue(search('dam'))
 def test_count(self): self.assertGreater(len(entries()),150)
if __name__=='__main__': unittest.main()
