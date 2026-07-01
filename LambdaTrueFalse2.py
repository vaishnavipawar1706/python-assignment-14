# write a lambda function which accepts one  number and returns True if number divisible by 5 otherwise False

Result = (lambda x: x % 5 == 0 )

def main():
    print(Result(100))
    
    print(Result(13))
    
    print(Result(10))

    
if __name__ == "__main__":
    main()
