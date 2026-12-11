# VoiceCraft Lip-Reading System

VoiceCraft is a deep-learning lip-reading application based on LipNet. It
processes short videos of a speaker, extracts the mouth region, and transcribes
the visible speech using a TensorFlow/Keras model with CTC decoding.

The project provides:

- a Streamlit web interface for browsing sample videos and viewing predictions;
- a FastAPI endpoint for submitting videos and receiving predictions as JSON.

## Features

- Lip-region frame extraction with OpenCV
- TensorFlow 3D convolution and Bidirectional LSTM model
- CTC greedy decoding
- Streamlit demonstration interface
- FastAPI video-upload API
- Pretrained TensorFlow checkpoint support

## Project Structure

```text
lepNet Model/
|-- main.py             # FastAPI application
|-- streamlitapp.py     # Streamlit web interface
|-- modelutil.py        # LipNet model definition and checkpoint loader
|-- utils.py            # Video preprocessing and character vocabulary
|-- models/             # TensorFlow model checkpoint
|-- data/
|   |-- s1/             # Sample MPG videos
|   `-- alignments/s1/   # Transcript alignment files
|-- images/logo.png     # Streamlit sidebar logo
|-- test_video.mp4      # Converted preview video
`-- animation.gif        # Processed mouth-region preview
```

## Requirements

- Windows
- Python 3.11
- TensorFlow 2.15
- FastAPI
- Uvicorn
- Streamlit
- OpenCV
- NumPy
- ImageIO
- FFmpeg

The project includes a local virtual environment in `env/`. It was created with
Python 3.11 and contains TensorFlow and the supporting packages. FFmpeg must
either be installed on the system or available in `PATH`.

## Installation

### 1. Open the project directory

```powershell
cd "lepNet Model"
```

### 2. Activate the existing virtual environment

```powershell
.\env\Scripts\Activate.ps1
```

If PowerShell blocks the activation script, enable local script execution for
the current process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\env\Scripts\Activate.ps1
```

Alternatively, create a new virtual environment and install the dependencies:

```powershell
py -3.11 -m venv env
.\env\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install tensorflow==2.15.0 fastapi uvicorn streamlit opencv-python numpy imageio python-multipart
```

## Model Setup

The application loads pretrained weights from:

```text
models/checkpoint
```

Keep `checkpoint.data-00000-of-00001` and `checkpoint.index` inside the
`models/` directory.

The model expects 75 grayscale mouth-region frames with an input shape of
`75 x 46 x 140 x 1`.

## Running the Streamlit Application

```powershell
streamlit run streamlitapp.py
```

Then open the local URL printed in the terminal, normally
`http://localhost:8501`.

The Streamlit interface lets you select a sample video from `data/s1/`,
displays the original and processed mouth-region video, and shows both the
ground-truth alignment and model prediction.

## Running the FastAPI Server

```powershell
python main.py
```

The API will start on `http://localhost:8000`.

Interactive API documentation is available at:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Prediction API

### Endpoint

```text
POST /predict/
```

Upload a video file as multipart form data:

```powershell
curl.exe -X POST "http://localhost:8000/predict/" -F "file=@test_video.mp4"
```

Example response:

```json
{
  "prediction": "set white with f"
}
```

The exact prediction depends on the input video and loaded checkpoint.

## Video Processing

For each uploaded video, the backend:

1. Saves the file temporarily in `temp/`.
2. Reads all video frames with OpenCV.
3. Converts frames to grayscale.
4. Crops the mouth region to approximately `140 x 46` pixels.
5. Normalizes the frame sequence.
6. Runs the LipNet model.
7. Applies greedy CTC decoding.
8. Removes the temporary video and returns the prediction.

## Troubleshooting

### TensorFlow model fails to load

- Confirm that `models/checkpoint.index` and
  `models/checkpoint.data-00000-of-00001` exist.
- Run commands from the project root directory so relative paths resolve
  correctly.
- Use the included Python 3.11 environment or TensorFlow 2.15.

### FFmpeg is missing

Install FFmpeg and confirm that this command works:

```powershell
ffmpeg -version
```

### `ffmpeg` conversion errors in Streamlit

The Streamlit app expects compatible `.mpg` sample files and an FFmpeg binary
available in `PATH`.

### Upload request fails

Make sure `python-multipart` is installed and that the video is sent using the
`file` multipart field.

## Notes

- Uploaded API files are stored only temporarily in `temp/` and removed after
  successful processing.
- The Streamlit app processes videos from `data/s1/` rather than accepting an
  upload.
- The character vocabulary includes lowercase letters, selected punctuation,
  digits, and spaces.
