def encryptRailFence(text, key):
    rail = [['\n' for _ in range(len(text))] for _ in range(key)]

    direction_down = False
    row, col = 0, 0

    for char in text:
        # Change direction at top or bottom rail
        if row == 0 or row == key - 1:
            direction_down = not direction_down

        rail[row][col] = char
        col += 1

        row += 1 if direction_down else -1

    # Read zigzag row by row
    result = []
    for i in range(key):
        for j in range(len(text)):
            if rail[i][j] != '\n':
                result.append(rail[i][j])

    return "".join(result)


def decryptRailFence(cipher, key):
    rail = [['\n' for _ in range(len(cipher))] for _ in range(key)]

    direction_down = None
    row, col = 0, 0

    # Mark zigzag pattern with *
    for _ in range(len(cipher)):
        if row == 0:
            direction_down = True
        if row == key - 1:
            direction_down = False

        rail[row][col] = '*'
        col += 1

        row += 1 if direction_down else -1

    # Fill cipher letters
    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if rail[i][j] == '*' and index < len(cipher):
                rail[i][j] = cipher[index]
                index += 1

    # Read zigzag to get original text
    result = []
    row, col = 0, 0

    for _ in range(len(cipher)):
        if row == 0:
            direction_down = True
        if row == key - 1:
            direction_down = False

        result.append(rail[row][col])
        col += 1

        row += 1 if direction_down else -1

    return "".join(result)


# Driver code
if __name__ == "__main__":
    message = "HELLOWORLD"
    key = 3

    encrypted = encryptRailFence(message, key)
    print("Encrypted:", encrypted)

    decrypted = decryptRailFence(encrypted, key)
    print("Decrypted:", decrypted)
