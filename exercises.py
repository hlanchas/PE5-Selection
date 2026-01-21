"""
PYTHON SELECTION PRACTICE
-------------------------
There are three tasks in this file.
Task 1 has a syntax error that prevents the file from running.
Fix Task 1 first, then move on to Tasks 2 and 3!
"""

# ==========================================
# TASK 1: THE SYNTAX FIX (IF)
# ==========================================
def check_boiling(temp):
    """
    Instructions:
    This function should return "Boiling!" if temp is >= 100.
    The code below is broken. Fix the syntax (colon and indentation).
    """
    
    # --- FIX THE CODE BELOW ---
    if temp >= 100
    return "Boiling!"
    # --------------------------
    
    return "Not boiling yet."


# ==========================================
# TASK 2: THE BOUNCER (IF / ELSE)
# ==========================================
def check_password(password):
    """
    Instructions:
    Check if the password is exactly "secret123".
    - IF it matches, return "Access Granted"
    - ELSE, return "Access Denied"
    """
    
    # --- WRITE YOUR CODE HERE ---

    pass # Remove this line when you start writing

    # ----------------------------


# ==========================================
# TASK 3: THE TICKET BOOTH (IF / ELIF / ELSE)
# ==========================================
def get_ticket_price(age):
    """
    Instructions:
    Return the price based on age:
    - Under 12:      return 5
    - 12 to 64:      return 10
    - 65 or older:   return 7
    """
    
    # --- WRITE YOUR CODE HERE ---

    return 0 # Placeholder

    # ----------------------------


# ==========================================
# STUDENT SELF-CHECK
# ==========================================
# This block runs automatically when you press "Run"
if __name__ == "__main__":
    print("\n--- 🟢 STARTING SELF-CHECK ---")

    print("\n[Task 1] Boiling Water Check:")
    print(f"   Input: 100 | Expected: Boiling!       | Result: {check_boiling(100)}")
    print(f"   Input: 50  | Expected: Not boiling... | Result: {check_boiling(50)}")

    print("\n[Task 2] Password Check:")
    print(f"   Input: 'secret123' | Expected: Access Granted | Result: {check_password('secret123')}")
    print(f"   Input: 'pizza'     | Expected: Access Denied  | Result: {check_password('pizza')}")

    print("\n[Task 3] Ticket Prices:")
    print(f"   Input: 10 (Child)  | Expected: 5  | Result: {get_ticket_price(10)}")
    print(f"   Input: 30 (Adult)  | Expected: 10 | Result: {get_ticket_price(30)}")
    print(f"   Input: 70 (Senior) | Expected: 7  | Result: {get_ticket_price(70)}")
    
    print("\n--- 🏁 CHECK FINISHED ---")
