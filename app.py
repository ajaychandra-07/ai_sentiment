from textblob import TextBlob
from wordcloud import WordCloud
import matplotlib.pyplot as plt

print("="*60)
print("        AI SENTIMENT ANALYZER")
print("="*60)

history=[]

while True:

    print("\n1. Analyze Text")
    print("2. View History")
    print("3. Exit")

    choice=input("\nEnter Choice : ")

    if choice=="1":

        text=input("\nEnter your sentence:\n")

        blob=TextBlob(text)

        polarity=blob.sentiment.polarity

        subjectivity=blob.sentiment.subjectivity

        if polarity>0:
            sentiment="Positive 😊"

        elif polarity<0:
            sentiment="Negative 😞"

        else:
            sentiment="Neutral 😐"

        print("\n----------- RESULT -----------")

        print("Text :",text)
        print("Sentiment :",sentiment)
        print("Polarity :",round(polarity,2))
        print("Subjectivity :",round(subjectivity,2))

        history.append({
            "text":text,
            "sentiment":sentiment,
            "polarity":polarity
        })

        cloud=WordCloud(
            width=800,
            height=400,
            background_color="white"
        ).generate(text)

        plt.imshow(cloud)
        plt.axis("off")
        plt.title("Word Cloud")
        plt.show()

    elif choice=="2":

        if len(history)==0:
            print("\nNo history available.")

        else:

            print("\nAnalysis History\n")

            for i,item in enumerate(history,1):

                print(i)
                print("Sentence :",item["text"])
                print("Sentiment :",item["sentiment"])
                print("Polarity :",round(item["polarity"],2))
                print("-"*40)

    elif choice=="3":

        print("\nThank You")
        break

    else:
        print("Invalid Choice")