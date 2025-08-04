import streamlit as st
from langchain_community.llms import OpenAI

st.title('GeekCook 🍳 || Recipe Recommendation System')

# Collect API key from the sidebar
openai_api_key = st.sidebar.text_input('Enter your OpenAI API key:', type='password')

def generate_recommendations(input_text, api_key):
    try:
        # Pass the provided API key correctly
        llm = OpenAI(temperature=0.7, openai_api_key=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)
        prompt = f"Given the ingredients: {input_text}, suggest an easy-to-cook step-by-step recipe."
        response = llm.invoke(prompt)
        return response
    except Exception as e:
        return f"An error occurred: {str(e)}"

# User form input
with st.form('my_form'):
    user_input = st.text_area('Enter your preferred ingredients (separated by commas):')
    submitted = st.form_submit_button('Get Recipe Recommendations')

# When form is submitted
if submitted:
    if openai_api_key.startswith('sk-'):
        recommended_recipe = generate_recommendations(user_input, openai_api_key)
        st.info(recommended_recipe)
    else:
        st.error("Please enter a valid OpenAI API key starting with 'sk-'.")
