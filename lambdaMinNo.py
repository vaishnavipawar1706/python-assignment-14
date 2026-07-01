# write a lambda function which accepts two numbers and returns minimum number


Minimum = lambda x, y : x if x < y else y

def main():
    print(Minimum(10,2))
    
    print(Minimum(10,20))
    
if __name__ == "__main__":
    main()