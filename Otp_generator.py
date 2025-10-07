import random

def generate_otp(length=6):
    if length<=0 :
        raise ValueError("Otp length is must be positive")
    otp=''.join([str (random.randint(0,9)) for _ in range(length)])
    return otp

otp = generate_otp()
print(f"You'r OTP is : {otp}")