import streamlit as st
from openai import OpenAI

# Create an OpenAI client
client = OpenAI()

# Define the system message
system_message = {
    "role": "system",
    "content": "You are a helpful assistant that helps with Python programming questions."
}

# Streamlit app
def main():
    st.title("Python Programming Assistant")
    user_input = st.text_input("Ask your Python programming question here:")
    if st.button("Get Answer"):
        if user_input:
            # User message
            user_message = {
                "role": "user",
                "content": user_input
            }
            # Get the response from the model
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[system_message, user_message]
            )
            # Extract the assistant's message
            assistant_message = response.choices[0].message.content
            # Display the assistant's message
            st.write(assistant_message)
        else:
            st.write("Please enter a question.")

if __name__ == "__main__":
    main()