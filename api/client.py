import streamlit as st
import requests

# --- Streamlit UI Setup ---
st.title("Situation Helper App")
st.markdown("Connects to a LangServe backend to get advice, motivation, and solutions.")

# Base URL for the LangServe API
BASE_URL = "http://localhost:8000"


def send_request(endpoint, user_input):
    """
    Sends a POST request to the specified LangServe endpoint.
    The payload structure is updated to use 'query' as the input variable key,
    which helps fix the common 422 Pydantic error.
    """
    # CRITICAL FIX: The payload now uses 'query' as the input variable key
    data = {"input": {"query": user_input}}
    
    # Construct the full URL
    url = f"{BASE_URL}/{endpoint}/invoke"
    
    st.info(f"Sending request to: {url}")
    
    try:
        response = requests.post(url, json=data, timeout=30)
            
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            st.error(f"Error 404 (Not Found): Double-check that your server (app.py) is running and the path '{endpoint}' is spelled correctly in both files.")
        elif response.status_code == 422:
            st.error(f"Error 422 (Unprocessable Entity): Input data structure failed Pydantic validation. The server expects 'query'. Details: {response.text}")
        else:
            st.error(f"Error: {response.status_code} - {response.text}")
        
        return None

    except requests.exceptions.ConnectionError:
        st.error(f"Connection Error: Could not connect to the LangServe API at {BASE_URL}. Ensure your server (app.py) is running on port 8000.")
    except Exception as e:
        st.error(f"An unexpected error occurred: {str(e)}")
    
    return None


# --- Section 1: Advice Input ---
st.subheader("Get Advice (Gemini)")
input1 = st.text_input("Enter situation for advice:", key="input1")
if st.button("Submit Advice", key="submit1"):
    if input1:
        with st.spinner('Generating advice...'):
            result = send_request("advice", input1)
            if result:
                st.success(f"Advice: {result.get('output', 'No output received.')}")
    else:
        st.warning("Please enter a situation for advice.")

st.markdown("---")

# --- Section 2: Motivation Input ---
st.subheader("Get Motivation (LLaMA 3 via Groq)")
input2 = st.text_input("Enter situation for motivation:", key="input2")
if st.button("Submit Motivation", key="submit2"):
    if input2:
        with st.spinner('Generating motivation...'):
            result = send_request("motivation", input2)
            if result:
                st.success(f"Motivation: {result.get('output', 'No output received.')}")
    else:
        st.warning("Please enter a situation for motivation.")

st.markdown("---")

# --- Section 3: Solution Input ---
st.subheader("Get Solution (BART Summarizer)")
input3 = st.text_input("Enter situation for solution:", key="input3")
if st.button("Submit Solution", key="submit3"):
    if input3:
        with st.spinner('Generating solution...'):
            result = send_request("solution", input3)
            if result:
                st.success(f"Solution: {result.get('output', 'No output received.')}")
    else:
        st.warning("Please enter a situation for solution.")