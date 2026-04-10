# def chatbot():
#     print("Chatbot: Hi! I'm your simple chatbot.Type 'bye'")
#     while True:
#         user_input= input("you: ").lower()
#         if user_input=="bye":
#             print("Chatbot: Goodbye! Have a nice day ")
#             break
#         elif "hello" in user_input or "hi " in user_input:
#             print ("chatbot: Hello! Hope can i help you?")

#         elif "help "in user_input:
#           print("chatbot: i can chat with you .try saying ") 






#         else:
#             print("Chatbot: sorry, i don't understand that")
# chatbot()



# Hotel Management Chatbot

rooms = {
    "single": 5,
    "double": 3,
    "suite": 2
}

prices = {
    "single": "₹1500-₹2500",
    "double": "₹2500-₹4000",
    "suite": "₹5000-₹8000"
}

ratings = {
    "single": 4.0,
    "double": 4.3,
    "suite": 4.7
}

bookings = []

def show_rooms():
    print("\nAvailable Room Types:")
    for room, count in rooms.items():
        print(f"{room.capitalize()} Rooms: {count}")

def check_availability(room_type):
    if room_type in rooms:
        return rooms[room_type] > 0
    return False

def book_room():
    name = input("Enter your name: ")
    room_type = input("Enter room type (single/double/suite): ").lower()

    if check_availability(room_type):
        rooms[room_type] -= 1
        bookings.append({"name": name, "room": room_type})
        print(f"Booking confirmed for {name} in {room_type} room.")
    else:
        print("Sorry, room not available.")

def cancel_booking():
    name = input("Enter your name to cancel booking: ")
    for booking in bookings:
        if booking["name"].lower() == name.lower():
            rooms[booking["room"]] += 1
            bookings.remove(booking)
            print(f"Booking cancelled for {name}.")
            return
    print("No booking found under that name.")

def show_price_range():
    print("\nRoom Price Ranges:")
    for room, price in prices.items():
        print(f"{room.capitalize()} Room: {price}")

def show_ratings():
    print("\nRoom Ratings:")
    for room, rating in ratings.items():
        print(f"{room.capitalize()} Room: {rating} stars")

def suggest_hotel():
    print("\nHotel Suggestions:")
    suggestions = [
        {"name": "Sunrise Inn", "rating": 4.2, "price_range": "₹2000-₹4000"},
        {"name": "Luxury Stay", "rating": 4.8, "price_range": "₹5000-₹8000"},
        {"name": "Budget Lodge", "rating": 3.9, "price_range": "₹1000-₹2000"}
    ]
    for s in suggestions:
        print(f"{s['name']} - Rating: {s['rating']} - Price: {s['price_range']}")

def chatbot():
    print("Welcome to Hotel Chatbot!")
    print("Type 'help' to see options.\n")

    while True:
        user_input = input("You: ").lower()

        if "help" in user_input:
            print("\nCommands:")
            print("1. show rooms")
            print("2. book room")
            print("3. availability")
            print("4. suggest hotel")
            print("5. price range")
            print("6. rating")
            print("7. cancel booking")
            print("8. exit")

        elif "show" in user_input:
            show_rooms()

        elif "book" in user_input:
            book_room()

        elif "availability" in user_input:
            room_type = input("Enter room type: ").lower()
            if check_availability(room_type):
                print("Room available")
            else:
                print("Not available")

        elif "suggest" in user_input:
            suggest_hotel()

        elif "price" in user_input:
            show_price_range()

        elif "rating" in user_input:
            show_ratings()

        elif "cancel" in user_input:
            cancel_booking()

        elif "exit" in user_input:
            print("Thank you for visiting!")
            break

        else:
            print("I didn't understand. Type 'help'.")

chatbot()
