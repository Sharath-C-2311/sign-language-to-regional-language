import cv2
import mediapipe as mp
import numpy as np
from tensorflow.keras.models import load_model
from deep_translator import GoogleTranslator
from gtts import gTTS
import pygame
import threading
import os
import uuid
import time

# Load model and labels
model = load_model('gesture_model.h5')
labels = np.load('labels.npy')

# Initialize MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

# Initialize pygame mixer
pygame.mixer.init()

# Globals
lock = threading.Lock()
last_spoken_label = None

def translate_and_speak(text, language_code='kn'):         #...............here here changing the language option
    with lock:
        try:
            # Translate text
            translated = GoogleTranslator(source='auto', target=language_code).translate(text)
            print("Translated:", translated)

            # Create unique MP3 file
            filename = f"{uuid.uuid4()}.mp3"
            temp_path = os.path.join(os.getenv('TEMP'), filename)
            gTTS(text=translated, lang=language_code).save(temp_path)

            # Play sound
            pygame.mixer.music.load(temp_path)
            pygame.mixer.music.play()

            # Wait for playback to finish
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)

            # Delete file safely
            if os.path.exists(temp_path):
                os.remove(temp_path)

        except Exception as e:
            print("Error in translation or speech:", e)

def speak_async(text):
    threading.Thread(target=translate_and_speak, args=(text,), daemon=True).start()

# Start webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    image = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            data = []
            for lm in hand_landmarks.landmark:
                data.extend([lm.x, lm.y, lm.z])
            data = np.array(data).reshape(1, -1)

            prediction = model.predict(data, verbose=0)
            index = np.argmax(prediction)
            label = labels[index]

            cv2.putText(image, label, (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)

            # Speak only if label has changed
            if label != last_spoken_label:
                speak_async(label)
                last_spoken_label = label

    cv2.imshow("Real-time Gesture", image)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

'''Language Name	Code	Notes
English	en	
Hindi	hi	
Tamil	ta	
Telugu	te	
Kannada	kn	
Bengali	bn	
Marathi	mr	
Gujarati	gu	
Urdu	ur	
Punjabi	pa	
Malayalam	ml	
Sanskrit	sa	Supported via Hindi voice
Spanish	es	
French	fr	
German	de	
Arabic	ar	
Chinese (Mandarin)	zh-CN	
Japanese	ja	
Korean	ko	
Russian	ru	
Italian	it	
Portuguese	pt	
Nepali	ne	
'''