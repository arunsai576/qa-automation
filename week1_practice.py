Project_name = "Learn Python"
Total_tests_run = 5
Tests_passed = 4
Tests_failed = Total_tests_run - Tests_passed
Pass_percentage = "X"
Execution_date = "2024-04-03"
build_passed= True
Environment = "Production"

print(f"name: {Project_name}" )
print(f"tests run: {Total_tests_run}")
print(f"test passed: {Tests_passed}")
print(f"test failed : {Tests_failed}")
print(f"Pass Percentage : {Tests_passed/Total_tests_run*100}")
print(f"Execution date : {Execution_date}")
print(f"Build status: {'PASSED' if build_passed else 'FAILED'}")
print(f"Environment: {Environment}")