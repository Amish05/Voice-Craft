import base64
import tensorflow as tf
import streamlit as st
import imageio
import os
from utils import load_data, num_to_char
from modelutil import load_model
import numpy as np

# Setting the layout of streamlit as wide
st.set_page_config(layout='wide')

# Setting up sidebar
with st.sidebar:
    st.image("images/logo.png") 
    st.title("VoiceCraft")
    st.info('Originally developed from the LipNet deep learning model, the application lip reads from a video and transcribes what a person is actually saying.')

st.title('Lip-Reading Web App Of VoiceCraft')
# Generating a list of options or videos
options = os.listdir(os.path.join('data', 's1'))
selected_video = st.selectbox('Choose a video', options)

# Generate two columns
col1, col2 = st.columns(2)

if options:
    # Rendering the input video
    with col1:
        st.info('The video below displays the converted video in mp4 format. This is your input video.')
        filepath = os.path.join('data', 's1', selected_video)
        os.system(f'ffmpeg -i {filepath} -vcodec libx264 test_video.mp4 -y')

        # Rendering the video inside the web
        video = open('test_video.mp4', 'rb')
        video_bytes = video.read()
        st.video(video_bytes)

    with col2:
        st.info("Actual Transcript of the Input Video:")
        video, annotations = load_data(tf.convert_to_tensor(filepath))
        conv1 = tf.strings.reduce_join(num_to_char(annotations)).numpy().decode('utf-8')
        st.text(conv1)

        st.info("This is the post-processed gif of your input video. This is what our model (kinda) sees when making predictions")
        
        # Convert video frames to uint8
        video_np = video.numpy()
        video_uint8 = (video_np * 255).astype(np.uint8)
        
        # Ensure correct shape for saving as an image (height, width, channels)
        video_uint8 = video_uint8.squeeze()  # Remove any singleton dimensions if present
        
        # Debugging output
        print("Shape of video_uint8:", video_uint8.shape)
        print("Data type of video_uint8:", video_uint8.dtype)
        
        # Save the frames as a gif
        imageio.mimsave('animation.gif', video_uint8, duration=100)
        st.image('animation.gif', width=350)

        st.info("MODEL   PREDICTED   TRANSCRIPTION: ")
        model = load_model()
        yhat = model.predict(tf.expand_dims(video, axis=0))
        decoder = tf.keras.backend.ctc_decode(yhat, [75], greedy=True)[0][0].numpy()
        
        # Convert to text
        conv = tf.strings.reduce_join(num_to_char(decoder)).numpy().decode('utf-8')
        st.text(conv)
