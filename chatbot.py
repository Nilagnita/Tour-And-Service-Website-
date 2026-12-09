def get_response(message):
    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hi there! How can I help you plan your tour?"
    elif "package" in message:
        return "We offer tour packages to Darjeeling, Sikkim, Goa and more!"
    elif "price" in message:
        return "Our prices start from ₹5,000. Let me know your budget!"
    elif "thanks" in message or "thank you" in message:
        return "You're welcome! Let me know if you need anything else."
    else:
        return "Sorry, I didn’t understand that. Can you please rephrase?"