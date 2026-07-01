# write a lambda function which accepts three numbers and returns largest number

Largest = lambda x, y, z : x if x >y and x>z  else y if y > z else z

def main():
    
    print(Largest(10,20,30))   # 30
    
    print(Largest(55,65,25))
    
if __name__ == "__main__":
    main()