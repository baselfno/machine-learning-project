import pickle
import joblib
import numpy as np
import pandas as pd
import streamlit as st

# Step 1: Load skills from the file
def load_skills_from_file(file_path):
    try:
        with open(file_path, "r") as file:
            skills = [line.strip() for line in file if line.strip()]
        return skills
    except FileNotFoundError:
        st.error("Skills file not found. Please make sure the file exists.")
        return []

# File path to the skills file
file_path = "unique_skills.txt"
skills = load_skills_from_file(file_path)

# Step 2: Load the model and Label Encoder
knn = joblib.load("model/knn_n8_model.pkl")
X = pd.read_csv('data/input.csv')
X.drop(columns=['Unnamed: 0'], inplace=True, axis=1)

pkl_file = open('model/job_encoder.pkl', 'rb')
encoder = pickle.load(pkl_file)
pkl_file.close()

def predict_top_jobs(user_skills):
    user_skills_binary = [1 if skill in user_skills else 0 for skill in X.columns]
    
    # Predict probabilities for each class (job name)
    probabilities = knn.predict_proba([user_skills_binary])[0]
    
    # Get the top 5 job indices sorted by probability
    top_indices = probabilities.argsort()[::-1][:5]
    
    # Map indices to job names
    top_jobs = [encoder.inverse_transform([i])[0] for i in top_indices]
    return top_jobs

# Step 3: Streamlit Interface
# Sidebar for skill selection
st.sidebar.title("Skills Selection")
st.sidebar.write("Select your skills below:")
selected_skills = st.sidebar.multiselect("Select your skills", skills)

# Main content
st.title("Job Recommendation System")
st.write(
    """
    This system recommends the top jobs based on the skills you select.
    Please use the sidebar to choose your skills, and then click the button to get recommendations.
    """
)

# Button to submit and generate recommendations
if st.button("Get Job Recommendations"):
    if selected_skills:
        with st.spinner("Matching jobs based on your skills..."):
            matching_jobs = predict_top_jobs(selected_skills)

        st.write("### Jobs matching your skills:")
        if matching_jobs:
            # Display only job names
            results_df = pd.DataFrame(matching_jobs, columns=["Suitable Job Name"])
            st.table(results_df)
        else:
            st.warning("No matching jobs found. Please refine your skills selection.")
    else:
        st.info("Please select at least one skill to see matching jobs.")
