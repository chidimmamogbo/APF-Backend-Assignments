from resturant import Restaurant
from privileges import Admin
# 9-10. 

print("\n===============================")
resturant = Restaurant("Mama's Kitchen", "Nigerian")
resturant.describe_restaurant()

# 9-11. 
print("\n===============================")
admin = Admin("John", "Doe", 30, "Male", "johndoe@gmail.com", "123456789")
admin.privileges.show_privileges()
# 9-12. 

print("\n===============================")
admin = Admin("John", "Doe", 30, "Male", "johndoe@gmail.com", "123456789")
admin.privileges.show_privileges()

