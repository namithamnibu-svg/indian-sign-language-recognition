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

## Technologies Used
- Python
- OpenCV
- MediaPipe
- NumPy
- TensorFlow / Keras
- Flask
- HTML, CSS and JavaScript
- SQLite
-

## 4. System Data Flow

The complete processing workflow is described below:

| Stage | Processing | Output |
|---|---|---|
| 1 | Webcam captures sign movements | Video frames |
| 2 | OpenCV processes video frames | Ordered frames |
| 3 | MediaPipe extracts landmarks | Landmark coordinates |
| 4 | Preprocessing organises features | Numerical sequences |
| 5 | LSTM/GRU analyses movement patterns | Model predictions |
| 6 | Sentence decoder processes predictions | Readable sentence |
| 7 | Flask communicates with the frontend | Web response |
| 8 | Website displays the result | Predicted text |
| 9 | SQLite stores recognition details | Recognition records |

## 5. Module-Level Integration

The project is divided into three development modules, which are integrated to form a complete recognition system.

| Module | Main Responsibilities | Technologies |
|---|---|---|
| Member 1 – Computer Vision | Video capture, hand detection, landmark extraction and dataset preparation | OpenCV, MediaPipe, Python |
| Member 2 – Machine Learning | Data preprocessing, sequence model training, prediction and sentence decoding | Python, NumPy, TensorFlow/Keras |
| Member 3 – Web Application | Frontend development, Flask backend, database management and integration | HTML, CSS, JavaScript, Flask, SQLite |

### Integration Workflow

1. The computer vision module provides extracted landmark sequences.
2. The machine learning module processes the sequences and generates predictions.
3. The sentence decoder converts predictions into readable text.
4. The Flask backend receives and manages the recognition output.
5. The web interface displays the predicted sentence.
6. The database stores recognition records for future reference.

## 6. Proposed Project Directory Structure

```text
Indian-Sign-Language-Recognition/
│
├── src/
│   ├── app.py
│   ├── hand_detection.py
│   ├── landmark_extraction.py
│   ├── preprocessing.py
│   ├── model_training.py
│   ├── prediction.py
│   └── sentence_decoder.py
│
├── templates/
│   ├── index.html
│   └── history.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── dataset/
│   ├── videos/
│   └── landmarks/
│
├── models/
│   └── trained_model/
│
├── database/
│   └── recognition.db
│
├── README.md
├── requirements.txt
└── .gitignore
```

*Note: This is the proposed directory structure. Actual filenames and folders may change as the modules are developed and integrated.*

## 7. Expected System Output

The final system is intended to:

- Accept continuous Indian Sign Language video input.
- Extract and analyse relevant movement features.
- Recognise selected sentence patterns.
- Convert recognised signs into readable text.
- Display the predicted sentence through a web interface.
- Maintain a history of recognition results.

## 8. Future Scope

The system can be further enhanced with the following improvements:

- **Expanded Vocabulary:** Increase the number of recognised ISL signs and sentence patterns.
- **Improved Accuracy:** Enhance recognition performance across different signers, signing speeds and backgrounds.
- **Facial Expression Recognition:** Incorporate facial expressions and body posture to improve interpretation of signs.
- **Real-Time Processing:** Optimise the recognition pipeline for faster and smoother predictions.
- **Multilingual Text Output:** Extend the system to support translation of recognised sentences into multiple languages.
- **Enhanced Web Application:** Introduce additional features such as recognition history, user-friendly controls and performance visualisation.
- **Mobile Accessibility:** Explore the development of a mobile application for wider accessibility.

## 9. Conclusion

The Indian Sign Language Sentence Recognition System aims to combine computer vision, landmark extraction and deep learning to recognise continuous sign language movements and convert them into readable text.

By integrating OpenCV, MediaPipe, temporal sequence modelling and Flask-based web development, the project proposes a modular approach to ISL sentence recognition.

The collaboration of computer vision, machine learning and web application modules helps build the foundation for an accessible communication support system.

The project also provides opportunities for future improvements in recognition accuracy, real-time processing and support for a wider range of Indian Sign Language sentences.
