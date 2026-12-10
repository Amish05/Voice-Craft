# Voice Craft

Voice Craft is a Flutter application for assistive voice, sound, emotion, and lip-reading features. The app includes Firebase authentication and profile management, a light/dark theme, on-device TensorFlow Lite classification, and a lip-reading video prediction integration.

## Features

### Authentication and profile
- Splash screen with Firebase session detection
- Onboarding flow
- Email/password registration and login
- Name and profile-picture storage with Firebase Firestore and Firebase Storage
- Profile, email, and password updates
- Sign-out
- Shared preferences and provider-based app state

### Lip reading
- Select a video from the device gallery
- Preview and replay the selected video
- Upload the video to a prediction API
- Display the text returned in the API's `prediction` field

### Emotion recognition
- Capture a live camera frame or select an image from the gallery
- Run the bundled `emotion_model.tflite` model
- Display the top predicted emotion

### Sound identification
- Use the bundled YAMNet TensorFlow Lite model
- Capture live microphone audio on Android
- Display the top sound classification results

### App experience
- Responsive home and service cards
- Bottom navigation for services, profile, and settings
- Light and dark themes
- Feedback dialog
- Privacy policy dialog
- About/team pages

## Tech Stack

- Flutter and Dart
- Firebase Core, Authentication, Cloud Firestore, and Storage
- TensorFlow Lite (`tflite_flutter`)
- Android native `AudioRecord` bridge
- Camera and image picker
- Provider and SharedPreferences
- Google Fonts
- Video Player
- HTTP multipart uploads
- Permission Handler

## Current Platform Support

The application is implemented and configured primarily for Android.

| Platform | Status |
| --- | --- |
| Android | Primary target; Firebase and native live-audio integration are configured |
| iOS | Flutter project files exist; Firebase platform options and Android audio channel are not configured |
| macOS/Linux/Windows/Web | Generated project folders exist, but unsupported by `firebase_options.dart` and several native/mobile features |

The minimum Android SDK is `26` (Android 8.0).

## Project Structure

```text
lib/
├── main.dart                   # Firebase initialization and providers
├── SplashScreen/               # Splash and authentication routing
├── Splash/                     # Onboarding
├── Login/                      # Login UI
├── SignUp/                     # Registration UI
├── Home_Screen/                # Main app shell and navigation
├── services/                   # Service pages and card UI
├── LipsReading/                # Video picker and prediction upload
├── emotion/                    # Camera/gallery emotion recognition
├── Sound_ide/                  # Sound identification UI and YAMNet runner
├── Profile/                    # Profile and account management
├── Setting/                    # Theme, feedback, and privacy settings
├── Provider/                   # ChangeNotifier providers
├── utils/                      # Firebase auth and validation helpers
└── us/                         # Team/about pages

asets/
├── emotion/                    # Emotion TFLite model and labels
└── Sound_identification/        # YAMNet model and labels

android/                        # Android runner and native audio recording
ios/                            # iOS runner
images/                         # App icons and UI images
fonts/                          # Custom fonts
test/                           # Widget tests
```

## Prerequisites

- Flutter SDK compatible with Dart `>=3.1.0 <4.0.0`
- Android Studio or a compatible Android SDK
- Android device or emulator with API level 26 or newer
- A configured Firebase project
- A lip-reading prediction server for the video feature
- Java 17 for Android builds

## Installation

1. Clone or download the project.

```bash
git clone <your-repository-url>
cd Voice-Craft-main
```

2. Install Flutter dependencies.

```bash
flutter pub get
```

3. Verify your Flutter and Android setup.

```bash
flutter doctor
flutter doctor -v
```

4. Run the app on Android.

```bash
flutter run
```

## Firebase Setup

The Android project currently includes generated Firebase configuration in:

- `lib/firebase_options.dart`
- `android/app/google-services.json`
- `firebase.json`

To connect the app to your own Firebase project:

1. Create a Firebase project.
2. Add an Android app with your desired application ID.
3. Download the new `google-services.json` and replace `android/app/google-services.json`.
4. Install and run FlutterFire CLI:

```bash
dart pub global activate flutterfire_cli
flutterfire configure
```

5. Enable the required Firebase products:
   - Authentication: Email/Password
   - Cloud Firestore
   - Firebase Storage

6. Create a `Users` Firestore collection. Registration code stores records using the user's email as the document ID and uses fields such as:
   - `Name`
   - `Email`
   - `Password`
   - `ProfilePicture`

Use appropriate production Firebase Authentication and Firestore/Storage security rules. Do not store plaintext passwords in application data or Firestore in production.

## Lip-Reading API Setup

The lip-reading screen sends a multipart `POST` request to:

```text
http://192.168.18.52:8000/predict/
```

The video is sent as the `file` form field. The server should return JSON such as:

```json
{
  "prediction": "recognized text"
}
```

Before using this feature, replace the hard-coded address in [`lib/LipsReading/VideoUploader.dart`](lib/LipsReading/VideoUploader.dart) with your server URL and ensure that the server is reachable from the test device.

## Android Permissions

Camera, photo, and microphone access is requested by the relevant feature screens. The Android code also uses:

- Camera
- Microphone/audio recording
- Gallery/image selection
- Internet access

For a release build, verify that `android/app/src/main/AndroidManifest.xml` contains the necessary permissions, including:

```xml
<uses-permission android:name="android.permission.INTERNET"/>
<uses-permission android:name="android.permission.CAMERA"/>
<uses-permission android:name="android.permission.RECORD_AUDIO"/>
<uses-permission android:name="android.permission.READ_MEDIA_IMAGES"/>
```

Older Android gallery/version combinations may also require `READ_EXTERNAL_STORAGE`.

## Build Commands

Get dependencies:

```bash
flutter pub get
```

Analyze the project:

```bash
flutter analyze
```

Run tests:

```bash
flutter test
```

Build an Android APK:

```bash
flutter build apk --release
```

Build an Android app bundle:

```bash
flutter build appbundle --release
```

## TensorFlow Lite Assets

The app loads the emotion model and YAMNet model from the Flutter asset bundle.

- Emotion model: `asets/emotion/emotion_model.tflite`
- Emotion labels: `asets/emotion/labels_emotion.txt`
- Sound model: `asets/Sound_identification/yamnet.tflite`
- Sound labels: `asets/Sound_identification/yamnet_label_list.txt`

Live sound capture uses the Android `AudioRecord` API through a Flutter MethodChannel in:

- [`android/app/src/main/kotlin/com/example/voice_craft/MainActivity.kt`](android/app/src/main/kotlin/com/example/voice_craft/MainActivity.kt)
- [`lib/Sound_ide/Sound_live.dart`](lib/Sound_ide/Sound_live.dart)

## Known Limitations

- Web, macOS, Linux, and Windows are generated targets, not fully configured application targets.
- `lib/firebase_options.dart` only provides Android Firebase options.
- Live audio classification has an Android-native implementation and is not implemented as a cross-platform Dart service.
- The lip-reading API address is currently fixed to a local LAN address and must be replaced.
- Some buttons are placeholders, including `Recents` and `Clear Data`.
- Feedback submission is local to the dialog and is not currently persisted or sent to a backend.
- Emotion and sound inference quality depends on model inputs, device performance, and camera/audio conditions.

## Testing

The existing widget test verifies that the app starts and shows the splash screen.

```bash
flutter test
```

## Project Information

- Package name: `voice_craft`
- Application ID: `com.example.voice_craft`
- Version: `1.0.0+1`
- Minimum Android SDK: `26`
- Java compatibility: `17`

## Contributing

1. Create a branch for your change.
2. Keep platform-specific behavior isolated and document required permissions.
3. Run `flutter analyze` and `flutter test`.
4. Verify Firebase-dependent flows on a real device or emulator.
5. lipNet Model backend for lip read.
