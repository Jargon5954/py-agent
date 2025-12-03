from functions.get_file_content import get_file_content

def main():
    # Test 1: lorem.txt - should truncate at 10000 characters
    result = get_file_content("calculator", "lorem.txt")
    print("Test 1: lorem.txt (with truncation)")
    print(f"Content length: {len(result)} characters")
    print(f"Last 200 characters:\n{result[-200:]}")
    print()
    
    # Test 2: main.py
    result = get_file_content("calculator", "main.py")
    print("Test 2: main.py")
    print(result)
    print()
    
    # Test 3: pkg/calculator.py
    result = get_file_content("calculator", "pkg/calculator.py")
    print("Test 3: pkg/calculator.py")
    print(result)
    print()
    
    # Test 4: /bin/cat (outside working directory)
    result = get_file_content("calculator", "/bin/cat")
    print("Test 4: /bin/cat (should error)")
    print(result)
    print()
    
    # Test 5: pkg/does_not_exist.py (file doesn't exist)
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print("Test 5: pkg/does_not_exist.py (should error)")
    print(result)

if __name__ == "__main__":
    main()
