class SlamBook:
    def __init__(self):
        self.friends = {}
        self.questions = [
            "1. What's your nickname?",
            "2. What's your favorite color?",
            "3. What's your dream vacation spot?",
            "4. What's your favorite food?",
            "5. What's your hidden talent?",
            "6. What's your favorite movie?",
            "7. What's your  karaoke song?",
            "8. What's your most used emoji?",
            "9. What's your zodiac sign?",
            "10. What's one thing people don't know about you?"
        ]

    def add_friend(self):
        print("=== ADD A NEW FRIEND TO THE SLAM BOOK ===")
        name = input("Enter your friend's name: ")
        responses = []
        print(f"{name}, please answer these slam book questions:")
        for question in self.questions:
            response = input(question + ": ")
            responses.append(response)
        self.friends[name] = responses
        print(f"Thanks {name}! Your responses have been added to the slam book!")

    def view_slambook(self):
        print("=== SLAM BOOK ENTRIES ===")
        if not self.friends:
            print("No friends have signed your slam book yet!")
            return
            print(f"{name}'s Answers:")
            for i in range(len(self.questions)):
                print(f"{self.questions[i]}: {responses[i]}")
                print("- " * 40)

    def run(self):
        while True:
            print("=== DIGITAL SLAM BOOK ===")
            print("1. Add a friend to the slam book")
            print("2. View slam book entries")
            print("3. Exit")
            choice = input("Enter your choice (1/2/3): ")
            if choice == "1":
                self.add_friend()
            elif choice == "2":
                self.view_slambook()
            elif choice == "3":
                print("Thanks for using the Digital Slam Book!")
                break
            else:
                print("Invalid choice. Please try again.")
            if __name__ == "__main__":
               slam_book = SlamBook()
               slam_book.run()