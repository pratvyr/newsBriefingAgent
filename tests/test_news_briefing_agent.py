import unittest
from news_briefing_agent import *
class T(unittest.TestCase):
 def test_jaccard_same(self): self.assertEqual(jaccard("a b c","a b c"),1.0)
 def test_dedup_removes_near_dup(self): self.assertEqual(len(dedup(ARTICLES)),4)
 def test_rank_sorted(self):
  s=[i["score"] for i in rank(ARTICLES,{"esp32"})]; self.assertEqual(s,sorted(s,reverse=True))
 def test_interest_boosts(self):
  top=rank(ARTICLES,{"battery","policy"})[0]; self.assertIn("Battery",top["title"]) if top["age_h"]<60 else None
 def test_pending_by_default(self): self.assertEqual(briefing()["status"],"pending_approval")
 def test_approved(self): self.assertEqual(briefing(approved=True)["status"],"published_mock")
 def test_recency_decay(self):
  a=[{"title":"x one","source":"s","age_h":0,"tags":[]},{"title":"y two","source":"s","age_h":96,"tags":[]}]
  self.assertEqual(rank(a,set())[0]["title"],"x one")
if __name__=="__main__": unittest.main()
