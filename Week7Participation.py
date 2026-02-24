prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "

message = ""
while message != 'quit':
    message = input(prompt)
    if message != 'quit':
        print(message) 
    # If the user types quit, we repeat that back to the user.
    # I don't want it to do it, so what would I need to do