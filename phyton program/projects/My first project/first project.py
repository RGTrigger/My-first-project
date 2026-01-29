# Importing required libraries
import nltk
from textblob import TextBlob

# Downloading NLTK corpora
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')

# Function to get user input and analyze sentiment
def chatbot():
    user_input = input("Hello, I'm your chatbot. Please tell me something: ")
    # Analyzing the sentiment of user's input
    blob = TextBlob(user_input)
    sentiment = blob.sentiment.polarity
    # Determining whether sentiment is positive, negative or neutral
    if sentiment > 0:
        print("Your message has a positive sentiment.")
    elif sentiment < 0:
        print("Your message has a negative sentiment.")
    else:
        print("Your message is neutral.")

# Running the chatbot
chatbot()
