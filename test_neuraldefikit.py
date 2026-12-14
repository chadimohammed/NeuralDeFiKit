# test_neuraldefikit.py
"""
Tests for NeuralDeFiKit module.
"""

import unittest
from neuraldefikit import NeuralDeFiKit

class TestNeuralDeFiKit(unittest.TestCase):
    """Test cases for NeuralDeFiKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NeuralDeFiKit()
        self.assertIsInstance(instance, NeuralDeFiKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NeuralDeFiKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
