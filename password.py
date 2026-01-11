#import modules
import random
import time
import string



#starting "screen"
print("PASSword")
print()
print()
print("Will your password PASS this test?")
print("----------------------------------")
print()
print()

def generate_password():
    # ask user for password
    user_password = input("Enter your password:\n")
    # check if user_password is empty
    if user_password == "":
        print("Please enter a password.")
        return None

    # create variables to keep track of password strength
    strong = 0
    medium = 0
    weak = 0
    password_strength = ""  # variable to keep track of password strength
    # list for ints
    digits_in_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    has_digit = 0
    # Set of special characters
    charset = [
        '!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '=', '+', '[',
        '{', ']', '}', '\\', '|', ';', ':', "'", '"', ',', '<', '.', '>', '/', '?',
        '`'
    ]
    has_special_character = 0
    key = list(user_password)  # Convert to list for mutation
    newpass = ''

    # check criteria for user password
    # is user password at least 12-14 characters
    # variable to keep track of num of characters
    num_of_characters = len(user_password)
    num_of_ints = sum(char.isdigit() for char in user_password)
    num_of_special_chars = sum(char in charset for char in user_password)
    num_of_lowercases = sum(char.islower() for char in user_password)
    num_of_uppercases = sum(char.isupper() for char in user_password)

    # check num of characters in user password
    # if password is less than 10 characters or less add one to weak
    if num_of_characters < 10:
        weak += 1
        # if password is 10-14 chracters add one to medium
    elif num_of_characters >= 10 and num_of_characters <= 12:
        medium += 1
    # if password is more than 12 characters add one to strong
    else:
        strong += 1

    # check to see if user password contains numbers
    if num_of_ints == 0:
        weak += 1
    elif num_of_ints > 1 and num_of_ints <= 3:
        medium += 1
    else:
        strong += 1

    # keeping track of special characters
    if num_of_special_chars == 0:
        weak += 1
    elif num_of_special_chars > 1 and num_of_special_chars <= 3:
        medium += 1
    else:
        strong += 1

    # tracking upper and lowercases
    if num_of_lowercases == 0:
        weak += 1
    else:
        medium += 1

    if num_of_uppercases >= 1:
        strong += 1
    else:
        medium += 1

    # making sure input contains letters (not just random characters)
    contains_letters = any(char.isalpha() for char in user_password)
    if contains_letters is not True:
        weak += 1

    # loading screen before results
    print()
    print("Loading...")
    print("----------")
    print()
    time.sleep(5)

    # check and print user's password strength
    if strong > medium and strong > weak:
        print("\033[92mSTRONG")
    elif medium > strong and medium > weak:
        password_strength = "MEDIUM"
        print("\033[93mMEDIUM")
        print("\033[0m----------")
    else:
        password_strength = "WEAK"
        print("\033[91mWEAK")
        print("\033[0m----------")

    # creating decryption key by replacing random characters in user_password with numbers
    for i, char in enumerate(user_password):
        if char.lower() == "i":
            key[i] = str(1)
        elif char.lower() == "a":
            key[i] = str("@")
        elif char.lower() == "e":
            key[i] = str(3)
        elif char.lower() == "g":
            key[i] = str(9)

    key = "".join(key)

    # strengthening user's password if weak or medium
    if password_strength == "WEAK" or password_strength == "MEDIUM":
        # reverse cipher (reverse user_password)
        user_password = user_password[::-1]
        # Replacing random characters of the original password
        for i in user_password:
            if random.random() < 0.2:
                newpass += random.choice(charset)  # changing random characters
            if random.random() < 0.2:
                newpass += random.choice(string.digits)  # changing random numbers
            else:
                newpass += i

        # Printing result
        time.sleep(5)
        print()
        print("\033[0mGENERATING NEW PASSWORD...")
        print("\033[0m--------------------------")
        time.sleep(3)
        print()
        print("Your stronger password:", "\033[96m", newpass)
        print("\033[0mDecryption key: " + "\033[95m" + key + "*R")

        return newpass, key

    else:
        print("\033[0mDecryption key: " + "\033[95m" + key + "*R")

        return user_password, key


#decrypting the decrpyted password
def decrypt_password(passwords):
    # Prompt user to enter decryption key
    decryption_key = input("\nPlease enter the decryption key to decipher the password: ")

    # Decrypting password using the key
    for password, key in passwords.items():
        if decryption_key.lower() == key.lower():  # Convert both to lower case for case-insensitive comparison
            decrypted_password = ""
            for i, char in enumerate(password):
              #making sure decryption key and password length are the same
              if len(password) == len(decryption_key):
                if char.isdigit() and key[i].isdigit():
                    decrypted_password += string.ascii_letters[int(char) % 10]
                else:
                    #decrypted_password += char
                    decrypted_password += char
              else:
                decrypted_password += char
            print("Decrypted password:", "\033[96m" + decrypted_password)
            return

    print("Invalid decryption key. Password cannot be deciphered.")


def main():
    passwords = {}  # Dictionary to store passwords and their keys

    while True:
        strengthened_password, key = generate_password()
        passwords[strengthened_password] = key

        choice = input("\033[0mDo you want to strengthen another password? (yes/no): ")
        if choice.lower() != "yes":
            break

    decrypt_choice = input("\033[0mDo you want to decrypt a password? (yes/no): ")
    if decrypt_choice.lower() == "yes":
        decrypt_password(passwords)


if __name__ == "__main__":
    main()

