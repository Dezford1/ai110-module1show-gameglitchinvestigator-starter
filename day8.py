alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

def encrypt(original_text, shift_amount):
    cypher_text = ""

    for letter in original_text:
        shifted_position = alphabet.index(letter) + shift_amount
        shifted_position %= len(alphabet)

        cypher_text += alphabet[shifted_position]

    print(f"here is the encoded string: {cypher_text}")

def decrypt(original_text, shift_amount):
    decoded_text = ""
    for letter in original_text:
        shifted_position = alphabet.index(letter) - shift_amount
        shifted_position %= len(alphabet)

        decoded_text += alphabet[shifted_position]

    print(f"here is the decoded string: {decoded_text}")

#the encrypt and decrypt function dont matter anymore, caesar combines both

def caesar(original_text, shift_amount, encode_or_decode):
    output_text = ""

# by doing this, instead of adding the shift amount it subtraacts, therefore decoding it
    if encode_or_decode == "decode":
        shift_amount *= -1

    for letter in original_text: 
        

        if letter not in alphabet:
            output_text += letter
        else:
            #takes the index of the alphabet list and then either adds or subtracts it, then adds to the output list to form the new word
            shifted_position = alphabet.index(letter) + shift_amount
            #if it goes past 26 aka z, it takes the remainder, this makes it go to the beginning of the list.
            shifted_position %= len(alphabet)

            output_text += alphabet[shifted_position]

        print(f"here is the {encode_or_decode}d string: {output_text}")

    



should_continue = True

while should_continue:

    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt: \n").lower()
    text = input("type your message: \n").lower()
    shift = int(input("type the shift number:\n"))

    caesar(text,shift, direction) 

    restart = input("type yes to go again, no to stop\n").lower()
    if restart == "no":
        should_continue = False
        print("goodbye")



    