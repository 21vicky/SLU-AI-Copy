
import pandas as pd

new_examples = {
    "set_alarm": [
        "Set an alarm for 6:30 AM",
        "Wake me up at 9 tomorrow morning",
        "I need an alarm at 5 PM",
        "Set my wake up time to 7 AM",
        "Create an alarm for Monday at 6 AM",
        "Set an alarm for tonight",
        "I want to wake up at 8 AM",
        "Add a new alarm for 10 AM",
        "Set an alarm for 4:45 tomorrow",
        "Schedule my morning alarm",
        "Set a daily alarm at 6 AM",
        "Create a repeating alarm for weekdays",
        "Change my alarm to 7:30 AM",
        "Set an alarm for 8 PM",
        "Wake me up at 5:30 tomorrow",
    ],

    "create_reminder": [
        "Remind me to attend the interview",
        "Remind me to submit my assignment tomorrow",
        "Create a reminder for my appointment",
        "Remind me to buy groceries",
        "Set a reminder to finish my project",
        "Remind me about the team meeting at 3 PM",
        "Add a reminder to pay rent",
        "Remind me to send an email",
        "Create a reminder for Sunday",
        "Remind me to exercise every morning",
        "Schedule a reminder to study Python",
        "Remind me to charge my laptop",
        "Set a reminder for my birthday",
        "Remind me to call my friend tonight",
        "Notify me to complete the report by 5 PM",
    ],

    "get_weather": [
        "How is the weather outside",
        "Give me today's weather report",
        "Is it going to rain in Chennai",
        "What's the forecast for tomorrow",
        "Will the temperature increase today",
        "Is there a chance of thunderstorms",
        "Tell me the weather in Mumbai",
        "How hot will it be tomorrow",
        "Do I need an umbrella today",
        "Is it cloudy outside",
        "Show the weekly weather forecast",
        "What's the temperature right now",
        "Will it rain this evening",
        "Is the weather cold today",
        "Give me the forecast for Delhi",
    ],

    "play_music": [
        "Start playing music",
        "Play some Tamil songs",
        "Play a motivational playlist",
        "Play the latest hits",
        "I want to listen to classical music",
        "Play my workout playlist",
        "Put on some relaxing songs",
        "Play music by Anirudh",
        "Play some English songs",
        "Play romantic songs",
        "Play instrumental music",
        "Play music for studying",
        "Play my favourite playlist",
        "Start Tamil music",
        "Play relaxing music",
    ],

    "open_application": [
        "Open Microsoft Word",
        "Launch Google Chrome",
        "Start the Paint application",
        "Open my browser",
        "Launch Visual Studio",
        "Start the command prompt",
        "Open File Explorer",
        "Run Calculator on my computer",
        "Launch Spotify",
        "Open the settings application",
        "Start PowerShell",
        "Open my downloads folder",
        "Launch Microsoft Excel",
        "Start the terminal",
        "Open Task Manager",
    ],

    "search_web": [
        "Search Google for job openings",
        "Find Python projects for beginners",
        "Look up the latest technology news",
        "Search for data analyst interview questions",
        "Find tutorials on machine learning",
        "Search online for web development courses",
        "Look up artificial intelligence",
        "Find the official Python website",
        "Search for React documentation",
        "Find information about cloud computing",
        "Look for free programming courses",
        "Search for today's headlines",
        "Find SQL practice questions",
        "Look up how neural networks work",
        "Search for software developer jobs in India",
    ],

    "get_time": [
        "Can you tell me the time",
        "What's the current time",
        "Give me the current time",
        "What day of the week is it",
        "Tell me today's day",
        "What time is it in India",
        "Show the current time in New York",
        "Can I know the time now",
        "Tell me the month and year",
        "What's the time right now",
        "Is today Monday",
        "Which day is tomorrow",
        "What year is it",
        "Display today's date",
        "Tell me the current time in London",
    ],

    "greeting": [
        "Hey there",
        "Good afternoon",
        "Good evening",
        "Hello assistant",
        "Hi assistant",
        "Hey, how is it going",
        "Nice to meet you",
        "How are things",
        "What's up",
        "Greetings",
        "Hi, good morning",
        "Hello there",
        "Hey, nice to see you",
        "Good day",
        "How are you doing today",
    ]
}


path = "dataset/intents.csv"

df = pd.read_csv(path)

added = pd.DataFrame(
    [
        (text, intent)
        for intent, texts in new_examples.items()
        for text in texts
    ],
    columns=["text", "intent"]
)

df["text"] = df["text"].str.strip()
added["text"] = added["text"].str.strip()

combined = pd.concat([df, added], ignore_index=True)

combined["text"] = combined["text"].str.strip()

combined = combined.drop_duplicates(
    subset=["text"],
    keep="first"
)

combined.to_csv(path, index=False)

print("Dataset update completed!")
print("Total samples:", len(combined))
print("\nIntent distribution:")
print(combined["intent"].value_counts().to_string())
print("\nMissing values:", combined.isnull().sum().sum())
print("Duplicate texts:", combined["text"].duplicated().sum())
