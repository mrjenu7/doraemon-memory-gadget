chat_history = []

def add_message(role, content):
    chat_history.append({"role": role, "content": content})

def get_memory():
    return chat_history[-5:]  # last 5 messages