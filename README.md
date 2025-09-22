# **🧠 Sign Language Recognition System**
This is a full-stack application for recognizing hand gestures used in sign language. 
It combines a Python-based machine learning API with a Node.js-powered web interface, allowing users to interact with the model in real time through a browser.

📦 **Technologies Used**
API: Python, Flask, TensorFlow, NumPy, OpenCV
Website: Node.js, Express.js, EJS, CSS


## AI model (API part)

### Features
  - Collects gesture data using webcam (main.py)
  - Loads and preprocesses data (load.py)
  - Trains a deep learning model (train.py)
  - Tests model accuracy (test.py)
  - Serves predictions via Flask API (api.py)


## 🌐 Website part

### Features

  - Sends gesture data to the Flask API
  - Displays prediction results in real time
  - Styled with custom CSS
  - Uses EJS templates for dynamic rendering


## 🚀 Getting Started
1. cd ai model
2. Set Up Python Environment (API)
      - python -m venv myenv
      - myenv\Scripts\activate  # Windows
      - source myenv/bin/activate  # macOS/Linux
      - pip install -r requirements.txt
3. Collect Gesture Data
      - Run main.py to start capturing gesture images (python main.py)
      - Load (python load.py)
      - Train the Model (python train.py)
      - Test the Model (python test.py)
4. Set Up Node.js Environment
      - cd website part
      - npm install
5. Run the API Server
      - python api.py
7. Run the Web Server
      - node index.js or nodemon index.js (if nodemon installed)
