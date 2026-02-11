def emoji(message):
    words = message.split(' ')
    # convert message into a list with a space and  each word seperated a comma
    emojis = {
        ":)": "😊",
        ":(": "😔"
    }
    output = ""
    for word in words:
        output += emojis.get(word, word) + " "
    return output


message= input(">")
print(emoji(message))