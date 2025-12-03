from functions.run_python_file import run_python_file

def main():
    # Test 1: main.py (usage instructions)
    result = run_python_file("calculator", "main.py")
    print("Test 1: main.py (usage instructions)")
    print(result)
    print()
    
    # Test 2: main.py with argument
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print("Test 2: main.py with argument '3 + 5'")
    print(result)
    print()
    
    # Test 3: tests.py
    result = run_python_file("calculator", "tests.py")
    print("Test 3: tests.py")
    print(result)
    print()
    
    # Test 4: ../main.py (should error)
    result = run_python_file("calculator", "../main.py")
    print("Test 4: ../main.py (should error)")
    print(result)
    print()
    
    # Test 5: nonexistent.py (should error)
    result = run_python_file("calculator", "nonexistent.py")
    print("Test 5: nonexistent.py (should error)")
    print(result)
    print()
    
    # Test 6: lorem.txt (should error)
    result = run_python_file("calculator", "lorem.txt")
    print("Test 6: lorem.txt (should error)")
    print(result)

if __name__ == "__main__":
    main()
