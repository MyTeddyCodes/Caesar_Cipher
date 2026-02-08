import sys

def caesar(text,shift):
    result=""
    for char in text:
        if char.isalpha():
            # Determine if we start at 'A' (65) or 'a' (97)
            start =ord('A') if char.isupper() else ord('a')
            # The Math:Shift,wrap with modulo26,and convert back to  a letter
            

            new_char=chr((ord(char) - start + shift) % 26 + start)
            result +=new_char
        else:
            result +=char
    return result

# These lines take the words and number you type after the filename

message=sys.argv[1]
shift_value=int(sys.argv[2])

print(caesar(message,shift_value))

