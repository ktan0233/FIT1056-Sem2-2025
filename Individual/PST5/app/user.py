class User:
    """A base class for all users in the system."""
    def __init__(self, user_id, name, password):   #__init__ is to initialize instance attributes
        self.id = user_id
        self.name = name     
        self.password=password   #new attribute: password
    def set_password(self):
        self.password=input("pls enter your password: ")  #new method
        
    def edit_password(self):
        new_password=input("pls enter your new password: ")   #new method can inherited by subclasses
        self.password=new_password
        print("Password change successfully.")
        
    def check_password(self,password):
        if self.password==password:
            return True
    def display_info(self):             #user can see their info 
        print(f"User ID: {self.id}")
        print(f"Name: {self.name}")


    
