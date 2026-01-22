import unittest

# Import the single student file
try:
    import exercises
except ImportError:
    print("CRITICAL ERROR: Could not find 'exercises.py'.")
    exit()
except SyntaxError:
    print("CRITICAL ERROR: 'exercises.py' still has a Syntax Error! Fix Task 1 first.")
    exit()

class TestSelectionLogic(unittest.TestCase):

    def test_task1_boiling(self):
        """Task 1: Check boiling logic"""
        self.assertEqual(exercises.check_boiling(100), "Boiling!")
        self.assertEqual(exercises.check_boiling(90), "Not boiling yet.")

    def test_task2_password(self):
        """Task 2: Check password logic"""
        self.assertEqual(exercises.check_password("secret123"), "Access Granted")
        self.assertEqual(exercises.check_password("wrong"), "Access Denied")

    def test_task3_tickets(self):
        """Task 3: Check ticket pricing"""
        self.assertEqual(exercises.get_ticket_price(10), 5)  # Child
        self.assertEqual(exercises.get_ticket_price(30), 10) # Adult
        self.assertEqual(exercises.get_ticket_price(70), 7)  # Senior

if __name__ == '__main__':
    unittest.main(verbosity=2)
