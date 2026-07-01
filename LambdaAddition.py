# write a lambda function which accepts two number and returns addition

Result = (lambda x, y: x + y)

def main():
    print("Addition of two numbers is :",Result(100,200))
    
    print("Addition of two numbers is :",Result(1,5))

    print("Addition of two numbers is :",Result(78,54))


if __name__ == "__main__":
    main()
