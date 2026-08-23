import streamlit as object_streamlit
from transformers import pipeline

# 1. Configure the look of the web browser tab
object_streamlit.set_page_config(page_title="AI Sentiment Analyzer", page_icon="🤖")

# 2. Safely download and load the AI model into your computer's memory
@object_streamlit.cache_resource
def load_model():
    # This uses a free, highly-rated pre-trained model called DistilBERT
    return pipeline("sentiment-analysis", model="distilbert/distilbert-base-uncased-finetuned-sst-2-english")

print("Initializing AI components...")
classifier = load_model()

# 3. Create the text headers on your web page
object_streamlit.title("🤖 My First AI Sentiment Analyzer")
object_streamlit.write("Type a sentence below to see if the AI thinks it sounds happy or sad.")

# 4. Create an interactive text input area
user_text = object_streamlit.text_area("Enter your sentence here:", placeholder="I had a fantastic day today!")

# 5. Create a clickable button and program what happens when it is clicked
if object_streamlit.button("Analyze Sentiment"):
    if user_text.strip():
        # Display a loading animation while the AI thinks
        with object_streamlit.spinner("The AI is reading your text..."):
            # Send the user's text to the AI model
            result = classifier(user_text)
            label = result[0]['label']
            confidence = result[0]['score'] * 100
            
            object_streamlit.subheader("Result:")
            # Display a green box for positive, or a red box for negative text
            if label == "POSITIVE":
                object_streamlit.success(f"😊 **Positive Tone** ({confidence:.1f}% confidence)")
            else:
                object_streamlit.error(f"😞 **Negative Tone** ({confidence:.1f}% confidence)")
    else:
        # Warning if they clicked the button without typing anything
        object_streamlit.warning("Please type something in the box first!")
