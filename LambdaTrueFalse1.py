# write a lambda function which accepts one  number and returns True if number is off otherwise False

Result = (lambda x: True if x % 2 != 0 else False)

def main():
    print(Result(101))
    
    print(Result(13))
    
    print(Result(10))

    
if __name__ == "__main__":
    main()
