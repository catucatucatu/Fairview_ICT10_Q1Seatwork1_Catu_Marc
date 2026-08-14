# Seatowrk 1
from pyscript import display, document

fullname = 'Marc Lance M. Catu'  # String
age1 = 14  # Integer
height1 = '165cm'  # String
countries_travel = ['Italy', 'South Korea', 'Japan']  # List
student_type = False  # Boolean
dictionary1 = {'color':'Blue','car_brand':'Toyota', 'shoe_size':7, 'best_friend':'Sir Ortiz'}  # Dictionary
fav_fruits = {'Apple', 'Orange', 'Banana', 'Lime', 'Grapes'}  # Set
days_7 = ('Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')

document.getElementById('result').innerHTML = f'Hello! My name is <i> {fullname}</i>! I am {age1} years old. I am {height1} tall.<br><br>I would love to travel to {countries_travel}. It is {student_type} that I am a new student. <br><br>Feel free to learn more about me here: <br><br>{dictionary1}. <br><br>Other than that, My favorite fruits are: <br><br>{fav_fruits}. <br><br>I am available every: <br><br>{days_7}. <br><br>Thank you!'
