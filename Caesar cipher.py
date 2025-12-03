alphabet=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

def encryption(plan_text,shift):
    ciper_text=""
    for char in plan_text:
        if char in alphabet:
            position=alphabet.index(char)
            new_position=(position+shift)%26
            ciper_text+=alphabet[new_position]            
        else:
            ciper_text+=char
    print(f" Here the text after encrypted {ciper_text} ")

def decryption(ciper_text,shift):
    plan_text=""
    for char in ciper_text:
        if char in alphabet:
            position=alphabet.index(char)
            new_position=(position-shift)%26
            plan_text+=alphabet[new_position]
        else:
            plan_text+=char
    print(f" Here the text after decrypted {plan_text} ")
repeat=False
while not repeat:
    what_u_want=input("Type 'encrypt' for encryption and Type 'decrypt' for decryption: ").lower()
    msge=input("Type your message: ").lower()
    msge_shift=int(input("How many letter do you want to shift: "))
       
    if what_u_want=="encrypt":
        encryption(plan_text=msge,shift=msge_shift)
    else:
        decryption(ciper_text=msge,shift=msge_shift)

    again=input("type 'yes' if you want to do again or Type 'no' for exit: " ).lower()
    if again=="no":
        repeat=True
        print("BYE EXIT FROM THE TEXT LOL")