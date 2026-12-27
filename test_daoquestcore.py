# test_daoquestcore.py
"""
Tests for DAOQuestCore module.
"""

import unittest
from daoquestcore import DAOQuestCore

class TestDAOQuestCore(unittest.TestCase):
    """Test cases for DAOQuestCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DAOQuestCore()
        self.assertIsInstance(instance, DAOQuestCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DAOQuestCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
