# write a lambda function which accepts one  number and returns True if number is even otherwise False

Result = (lambda x: True if x % 2 == 0 else False)

def main():
    print(Result(10))
    
if __name__ == "__main__":
    main()
