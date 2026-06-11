import streamlit as st 
import pickle 

# 1. Load the saved vectorizer and model
vectorizer = pickle.load(open('vectorizer.pkl', 'rb'))
model = pickle.load(open('model.pkl', 'rb'))

st.title("SPAM DETECTOR")

# 2. Get user input
input_sms = st.text_input("Enter the text")

#3. submit button
if st.button("Predict"):
    if input_sms == "":
        st.warning("Please enter some text first!")
    else:
        # Transform text and predict
        vector_input = vectorizer.transform([input_sms])
        result = model.predict(vector_input)[0]

#4. Display Result
        if result == 0:
            st.header("SPAM")
        else:
            st.header("Not Spam")
