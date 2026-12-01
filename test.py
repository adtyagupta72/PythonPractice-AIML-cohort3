import io 
import unittest 
def is_positive(n): 
    # Write your code here 
    if (n>0): 
        return True 
    else: return False 

class TestIsPositive(unittest.TestCase): 
    def test_positive(self): 
        # Write your code here — check that is_positive(5) is True 
        print(self.is_positive) 
    def test_negative(self): 
        # Write your code here — check that is_positive(-1) is False 
        print(self.is_positive)