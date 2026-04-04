defect_id = "DEF001"
summary = "Login button unresponsive on Safari"
description = "Clicking the login button does nothing after entering valid credentials"
steps_to_reproduce = "1. Open Safari. 2. Go to login page. 3. Enter valid credentials. 4. Click Login"
expected_result = "User should be redirected to dashboard"
actual_result = "Nothing happens, page stays on login screen"
severity = "Critical"
is_open = True
print(f"Defect ID: {defect_id}")
print(f"Summary: {summary}")
print(f"Description: {description}")
print(f"Steps to Reproduce: {steps_to_reproduce}")
print(f"Expected Result: {expected_result}")
print(f"Actual Result: {actual_result}")
print(f"Severity: {severity}")
print(f"Is Open: {is_open}")