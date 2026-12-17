import itertools
import string

def password_cracker(target_password):
    chars = string.ascii_lowercase + string.digits + string.punctuation
    print(f"جاري بدء عملية تخمين كلمة المرور: {target_password}...")
    
    for length in range(1, len(target_password) + 1):
        for attempt in itertools.product(chars, repeat=length):
            guess = ''.join(attempt)
            if guess == target_password:
                print(f"تم العثور على كلمة المرور: {guess}")
                return guess
    print("لم يتم العثور على الكلمة.")

# استبدل الكلمة أدناه بالكلمة التي تريد تخمينها
password_cracker("1234")
