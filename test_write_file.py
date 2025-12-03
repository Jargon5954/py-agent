from functions.write_file import write_file

def main():
    # Test 1: Overwrite lorem.txt
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print("Test 1: Overwrite lorem.txt")
    print(result)
    print()
    
    # Test 2: Create new file in subdirectory
    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print("Test 2: Create new file in pkg/morelorem.txt")
    print(result)
    print()
    
    # Test 3: Attempt to write outside working directory (should fail)
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print("Test 3: Attempt to write to /tmp/temp.txt (should error)")
    print(result)

if __name__ == "__main__":
    main()
