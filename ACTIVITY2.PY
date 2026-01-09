class EMPLOYEE:
    def __init__(self):
        print('employee created')

    def __del__(self):
        print("distructor called")

def Create_obj():
        print('making object..............')
        obj = EMPLOYEE()
        print('function end..............')
        return obj
    
print('calling create_obj() function.................')
obj = Create_obj()
print('program end..................')