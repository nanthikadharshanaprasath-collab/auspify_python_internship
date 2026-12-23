import random
import string
def generate_password(length):
    characters = string.ascii_letters + string.punctuation + string.digits
    password=''.join(random.choice(characters)for _ in range(length))
    return password
print("==password generated==")
while True:
    try:
        length=int(input("\n password length (ex 8,6,2,5):"))
        if length<4:
            print("password must have atleast 4 letters above")
            continue
        password = generate_password(length)
        print(f"\nUn Password :{password}")
    except ValueError:
        print("please enter numbers only")
        continue
    again=input("\n do you want other password also? (y/n):").lower()
    if again!='y':
        print("\n thank you , bye")
        break
