def agent(message):
    message = http://message.lower()
    if "login" in message or "password" in message:
        return "Category: Login Problem. Solution: Reset your password and check your email."
    elif "pay" in message or "money" in message:
        return "Category: Payment Problem. Solution: Check your transaction and contact support."
    else:
        return "Category: General. Solution: We received your problem and we will help you."

problem = input("Write your problem: ")
print(agent(problem)
