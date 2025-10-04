class Employee:
    def __init__(self):
        print("Employee created")
    def __del__(self):
        print("Destructor called")

def creat_obj():
    print('making object...')
    obj = Employee()
    print('function end...')
    return obj

print('calling creat_obj() function...')
obj = creat_obj()
print('program end...')