import requests
import streamlit as st
from streamlit_lottie import st_lottie
from PIL import Image

st.set_page_config(page_title="My Website", page_icon=":tada:", layout="wide")

def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

#-- Use local CSS ----
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
local_css("style/style.css")

#-- Load assets ----
lottie = load_lottieurl("https://assets5.lottiefiles.com/packages/lf20_fcfjwiyb.json")
#img = Image.open("images/example1.png")
#img2 = Image.open("images/example2.png")

#-- Header Section ----
with st.container():
    st.subheader("Steven's website")
    st.title("Welcome to My Website")
    st.write("This is a simple website built with Streamlit and Python.")
    st.write("Github: [Steven's GitHub](https://github.com/stevenlavelle1)")

    #-- What I do Section ----
with st.container():
    st.write("---")
    left_column, right_column = st.columns(2)
    with left_column:
        st.header("What I do")
        st.write("I am a software developer specializing in web development and data science.")
        st.write("I have experience with Python, JavaScript, and various web frameworks.")
    with right_column:
        st.lottie(lottie, height=300, key="coding")

with st.container():
    st.write("---")
    st.header("Projects")
    st.write("Here are some of my projects:")
    st.write("- Project 1: A web application for data visualization.")
    st.write("- Project 2: A machine learning model for predicting stock prices.")
    st.write("- Project 3: A mobile app for tracking fitness goals.")
    image_column, text_column = st.columns((1,2))
    with image_column:
        #st.image(img)
        st.empty()
    with text_column:
        st.subheader("Project 1: Data Visualization App")
        st.write("This project is a web application that allows users to visualize their data in various formats, including bar charts, line graphs, and scatter plots. It is built using Python and Streamlit.")
        st.markdown("[View Project](https://github.com/stevenlavelle1/Data-Visualization-App)")

#-- Contact Section ----
with st.container():
    st.write("---")
    st.header("Contact Me")
    st.write("Feel free to reach out to me via email or connect with me on LinkedIn.")
    contact_form = """
    <form action="https://formsubmit.co/stevenlavelle1@gmail.com" method="POST">
        <input type="hidden" name="_captcha" value="false">
        <input type="text" name="name" placeholder="Your Name" required>
        <input type="email" name="email" placeholder="Your Email" required>
        <textarea name="message" placeholder="Your Message Here"></textarea>
        <button type="submit">Send Message</button>
    </form>
    """
    left_column, right_column = st.columns(2)
    with left_column:
        st.markdown(contact_form, unsafe_allow_html=True)
    with right_column:
        st.empty()