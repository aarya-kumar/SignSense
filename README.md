# Multilingual-Sign-Language-Recognizer
This project aims to develop a multilingual sign language recognizer with support for American Sign Language (ASL), Indian Sign Language (ISL), and Russian Sign Language. The recognizer utilizes deep learning techniques and convolutional neural networks (CNN) to analyze sign language gestures and classify them into the respective languages.

## Python Version

This project is developed using Python version 3.10.11. Make sure you have Python 3.10.11 or a compatible version installed on your system.


## Setup Instructions

### 1. Create a Conda Environment
Run the following commands in your terminal or Anaconda Prompt to create and activate a conda environment with Python 3.10.11:

bash
conda create --name signlang python=3.9 -y
conda activate signlang



### 2. Install Requirements

Once inside the environment, install the required dependencies from requirements.txt:

bash
pip install -r requirements.txt


### 3. Run the Project

You need two terminals (CMD/Anaconda Prompt windows) open simultaneously:

Terminal 1 – Run Streamlit UI

This runs the chart visualization interface:

bash
streamlit run app.py


Terminal 2 – Run Sign Detection

This starts the multilingual sign detection process:

bash
python Multilingual_sign_language_recognizer.py


## Notes

- Streamlit UI (app.py) → Displays the chart/visualization only.

- Python Sign Detection Script (Multilingual_sign_language_recognizer.py) → Handles real-time sign   language recognition using your camera input.