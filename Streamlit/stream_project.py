
# st.title("MY First App")
# st.write("Hello Customer, Welcome to my first app")
#name = st.text_input("Enter your name")
#age = st.slider("Enter your age",10, 50) 

#if st.button("Submit"):
 #   st.write(f"Hello {name}, you are {age} years old.")

#import pandas as pd
#data = pd.DataFrame({
 #  'Age': [25, 30, 35, 40],
  #  'City': ['New York', 'Los Angeles', 'Chicago', 'Houston']
#})
#st.dataframe(data)

# import random
# import time
# st.title(" 🟩 Real Rolling Dice💘")
# #dice images
# dice_images = {
#     1: "https://upload.wikimedia.org/wikipedia/commons/thumb/1/ f/Die_face-1.svg/1200px-Die_face-1.svg.png",
#     2: "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5/Die_face-2.svg/1200px-Die_face-2.svg.png",
#     3: "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b1/Die_face-3.svg/1200px-Die_face-3.svg.png",
#     4: "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8/Die_face-4.svg/1200px-Die_face-4.svg.png",
#     5: "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9/Die_face-5.svg/1200px-Die_face-5.svg.png",
#     6: "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6/Die_face-6.svg/1200px-Die_face-6.svg.png"
# }
# #palceholder for the dice image
# placeholder = st.empty()

# #css for styling the button
# st.markdown("""
# <style>
#     @keyframes spin {
#         0% { transform: rotate(0deg); }
#         100% { transform: rotate720deg); }
#     }
#     .spin{
#         animation: spin 0.5s linear infinite;
#     }
# </style>
# """, unsafe_allow_html=True)
# #animation for the dice rolling
# for i in range(8):
#     num = random.randint(1, 6)
#     dice_placeholder.markdown
# (f'<img src="{dice_images[num]}" width="120" class="spin">', unsafe_allow_html=True)

# # final dice roll
# final = random.randint(1, 6)
# dice_placeholder.markdown(f'<img src="{dice_images[final]}" width="120">', unsafe_allow_html=True)          
# st.success(f"You rolled a : {final}")


# if st.button("Roll Dice"):
#     final = random.randint(1, 6)
#     st.success(f"You rolled a : {final}")
#     st.image(dice_images[final], caption=f"You rolled a {final}")

# layout and columns
# col1, col2, col3,col4 = st.columns(4)
# with col1:
#    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/1/f/Die_face-1.svg/1200px-Die_face-1.svg.png", caption="Left side")
# with col2:
#     st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/5/5/Die_face-2.svg/1200px-Die_face-2.svg.png", caption="Center side")
# with col3:
#     st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/b/b1/Die_face-3.svg/1200px-Die_face-3.svg.png", caption="Right side")
# with col4:
#     st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/6/6/Die_face-6.svg/1200px-Die_face-6.svg.png", caption="Fourth side")

# side bar
# st.sidebar.title("Choudhary Travels")
# option = st.sidebar.selectbox("Select your option", ["Home", "About Us", "Contact Us"])
# if option == "Home":
#     st.title("Welcome to Choudhary Travels")
#     st.write("We provide the best travel services for your comfort and convenience.")   
# if option == "About Us":
#     st.title("About Choudhary Travels")
#     st.write("Choudhary Travels is a leading travel agency that has been serving customers for over 20 years. We specialize in providing customized travel packages to suit your needs.")
# if option == "Contact Us":
#     st.title("Contact Choudhary Travels")
#     st.write("You can reach us at:")
#     st.write("Email: info@choudharytravels.com")
#     st.write("Phone: +1 (123) 456-7890")

# talking to the user
# import pyttsx3
# st.markdown(
#     "<h1 style='text-align: center; color: navy;'>Talking to the User</h1>",
#     unsafe_allow_html=True
# )
# st.image("D:\python\Streamlit\images\m.jpg", width=200, caption="Talking to the User")
# st.write("Welcome to the Talking to the User app. This app will talk to you and respond to your queries.")
# text = st.text_input("Enter your query")
# if st.button("Talk"):
#     if text:
#         engine = pyttsx3.init()
#         engine.say(text)
#         engine.runAndWait()
#     st.success(f"You said: {text}")
# else:
    
#     st.warning("Please enter a query to talk to the user.")

 

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# Page setup
st.set_page_config(page_title="Dashboard App", layout="wide")
st.title("Dashboard App")

# Upload CSV file
file = st.file_uploader("Upload your CSV file", type=["csv"])

if file is not None:

    try:
        df = pd.read_csv(file)

        # Check empty CSV
        if df.empty:
            st.warning("Your CSV file is empty.")
            st.stop()

        # Data preview
        st.subheader("Data Preview")
        st.dataframe(df.head(), use_container_width=True)

        # Detect numeric columns
        numeric_cols = df.select_dtypes(include="number").columns.tolist()

        if not numeric_cols:
            st.warning("No numeric columns found for visualization.")
            st.stop()

        # Sidebar controls
        st.sidebar.header("Controls")

        chart_type = st.sidebar.selectbox(
            "Select Chart Type",
            ["Line Chart", "Bar Chart", "Scatter Plot"]
        )

        # Select X and Y axis
        x_col = st.sidebar.selectbox("Select X-axis", df.columns)
        y_col = st.sidebar.selectbox("Select Y-axis", numeric_cols)

        # Visualization
        st.subheader("Visualization")
        if chart_type == "Bar Chart":
            chart_data = df[[x_col, y_col]].set_index(x_col)
            st.bar_chart(chart_data)

        elif chart_type == "Line Chart":
            chart_data = df[[x_col, y_col]].set_index(x_col)
            st.line_chart(chart_data)
        elif chart_type == "Scatter Plot":
            fig, ax = plt.subplots()
            ax.scatter(df[x_col], df[y_col])
            ax.set_xlabel(x_col)
            ax.set_ylabel(y_col)
            ax.set_title("Scatter Plot")
            st.pyplot(fig)
            plt.close(fig)
        # Statistics
        st.subheader("Statistics")
        st.write(df[y_col].describe())

    except Exception as e:
        st.error(f"Error reading CSV file: {e}")

else:
    st.info("Please upload a CSV file to visualize the data.")

    