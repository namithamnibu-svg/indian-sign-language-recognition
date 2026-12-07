# indian-sign-language-recognition
Indian Sign language recognition system
# Indian Sign Language Sentence Recognition System

## System Architecture

The system is divided into three main modules: Computer Vision, Machine Learning, and Web Application. The following flowchart illustrates how video input is processed and converted into a recognized sentence.

```mermaid
flowchart TD
    A["MODULE 1: COMPUTER VISION"]
    B["Webcam Video Input"]
    C["OpenCV Video Capture"]
    D["Frame Processing"]
    E["MediaPipe Detection"]
    F["Hand and Relevant Body Landmark Extraction"]
    G["Landmark Preprocessing"]

    H["MODULE 2: MACHINE LEARNING"]
    I["Sequence Data Input"]
    J["Trained LSTM / GRU Model"]
    K["Sign Recognition"]
    L["Predicted Sign Output"]

    M["MODULE 3: WEB APPLICATION"]
    N["Flask Backend"]
    O["Sentence Formation"]
    P["Display Recognized Sentence"]
    Q["Store Recognition History in SQLite"]

    A --> B --> C --> D --> E --> F --> G
    G --> H
    H --> I --> J --> K --> L
    L --> M
    M --> N --> O --> P
    O --> Q
```

### Module 1: Computer Vision
- Webcam video input
- OpenCV video capture
- Frame processing
- MediaPipe detection
- Hand and relevant body landmark extraction
- Landmark preprocessing

### Module 2: Machine Learning
- Sequence data input
- LSTM/GRU model processing
- Sign recognition
- Predicted sign output

### Module 3: Web Application
- Flask backend
- Sentence formation
- Display recognized sentence
- Store recognition history using SQLite

*Note: This diagram represents the proposed system workflow. Individual components should be marked as implemented only after they have been developed and tested.*

## Technologies Used
- Python
- OpenCV
- MediaPipe
- NumPy
- TensorFlow / Keras
- Flask
- HTML, CSS and JavaScript
- SQLite