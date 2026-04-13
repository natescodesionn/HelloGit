import sys

def caesar_cipher(message, shift):
    result = ""
    for char in message:
        if char.isalpha():
            shifted = (ord(char.upper()) - ord('A') + shift) % 26
            result += chr(shifted + ord('A'))
    return result

def format_output(encoded):
    blocks = [encoded[i:i+5] for i in range(0, len(encoded), 5)]
    lines = [blocks[i:i+10] for i in range(0, len(blocks), 10)]
    for line in lines:
        print(' '.join(line))

shift = int(sys.argv[1])
message = ""
for line in sys.stdin:
    message += line

encoded = caesar_cipher(message, shift)
format_output(encoded)
