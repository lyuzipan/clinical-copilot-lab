import sys, os, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from agent_loop import run
class T(unittest.TestCase):
    def test_escalate(self): self.assertEqual(run("chest pain")["action"], "escalate")
    def test_abstain(self): self.assertTrue(run("mild cough")["abstain"])
    def test_clinician(self): self.assertTrue(run("x")["clinician_decides"])
if __name__ == "__main__": unittest.main()
