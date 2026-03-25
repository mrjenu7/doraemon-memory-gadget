from gadget_engine import doraemon_memory_gadget
from memory import add_message

print("🤖 Doraemon Memory Gadget Activated!")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("👋 Goodbye!")
        break

    add_message("user", user_input)

    response = doraemon_memory_gadget(user_input)

    add_message("assistant", response)

    print("Doraemon:", response)