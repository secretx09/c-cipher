LETTERS = "A  B  C  D  E  F  G  H  I  J   K   L   M   N   O   P   Q   R   S   T   U   V   W   X   Y   Z".split()

message = "Xtdepc Htwxzes td ly lxlktyr eplnspc!"
key = 11
secret = ""

for letter in message:
    lower = letter.islower()
    letter = letter.upper()
    if letter in LETTERS:
        old_index = LETTERS.index(letter)
        new_index = (old_index + key)% len(LETTERS)
        if lower: 
            secret += LETTERS[new_index].lower()
        else: 
            secret += LETTERS[new_index]

    else: 
        secret += letter


print(secret)