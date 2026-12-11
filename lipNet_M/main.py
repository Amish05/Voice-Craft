import os
import shutil
import tensorflow as tf
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from modelutil import load_model
from utils import load_video, num_to_char

app = FastAPI()

# Load the model
try:
    model = load_model()
except Exception as e:
    print(f"Error loading model: {e}")

@app.post("/predict/")
async def predict(file: UploadFile = File(...)):
    try:
        # Ensure temp directory exists
        if not os.path.exists("temp"):
            os.makedirs("temp")

        # Save the uploaded video file
        file_location = f"temp/{file.filename}"
        with open(file_location, "wb") as f:
            f.write(file.file.read())

        # Process the video
        video_tensor = load_video(file_location)
        
        # Make prediction
        yhat = model.predict(tf.expand_dims(video_tensor, axis=0))
        decoder = tf.keras.backend.ctc_decode(yhat, [75], greedy=True)[0][0].numpy()
        prediction = tf.strings.reduce_join(num_to_char(decoder)).numpy().decode('utf-8')
        
        # Clean up the temporary file
        os.remove(file_location)

        return JSONResponse(content={"prediction": prediction})
    
    except Exception as e:
        print(f"Error processing request: {e}")
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
