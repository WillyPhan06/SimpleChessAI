import os
import unittest
import json
from ai.learning_ai import LearningAI

class TestPersistentAIKnowledge(unittest.TestCase):
    def setUp(self):
        self.knowledge_path = "data/test_ai_knowledge.json"
        # Remove file if exists
        if os.path.exists(self.knowledge_path):
            os.remove(self.knowledge_path)
        self.ai = LearningAI(knowledge_path=self.knowledge_path)

    def tearDown(self):
        if os.path.exists(self.knowledge_path):
            os.remove(self.knowledge_path)

    def test_save_and_load(self):
        # Simulate learning
        state = ((('A', '.', '.'), ('.', '.', '.'), ('.', '.', '.'), ('.', '.', '.')), ((3, 0), (2, 0)))
        self.ai.value_table[state] = 0.5
        self.ai._save_knowledge()
        # Create new instance and load
        ai2 = LearningAI(knowledge_path=self.knowledge_path)
        self.assertIn(state, ai2.value_table)
        self.assertEqual(ai2.value_table[state], 0.5)

    def test_missing_file(self):
        # Should initialize empty if file missing
        if os.path.exists(self.knowledge_path):
            os.remove(self.knowledge_path)
        ai2 = LearningAI(knowledge_path=self.knowledge_path)
        self.assertEqual(ai2.value_table, {})

    def test_corrupted_file(self):
        # Write invalid JSON
        with open(self.knowledge_path, "w") as f:
            f.write("not a json")
        ai2 = LearningAI(knowledge_path=self.knowledge_path)
        self.assertEqual(ai2.value_table, {})

if __name__ == "__main__":
    unittest.main()
