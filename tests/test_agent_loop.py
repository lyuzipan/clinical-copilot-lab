import sys, os, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from agent_loop import run
class T(unittest.TestCase):
    def test_escalate(self): self.assertEqual(run("chest pain")["action"], "escalate")
    def test_abstain(self): self.assertTrue(run("mild cough")["abstain"])
    def test_clinician(self): self.assertTrue(run("x")["clinician_decides"])
    def test_epigastric(self): self.assertEqual(run("epigastric pain 2 hours")["action"], "escalate")
    def test_thunderclap(self): self.assertIn("subarachnoid", run("thunderclap headache")["alert"])
    def test_neck(self): self.assertIn("meningitis", run("fever and neck stiffness")["alert"])
    def test_vomit_blood(self): self.assertIn("GI bleed", run("vomiting blood")["alert"])
    def test_suicidal(self): self.assertIn("self-harm", run("suicidal thoughts")["alert"])
if __name__ == "__main__": unittest.main()
