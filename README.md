# EIREE — Intelligent AI Voice Assistant

<p align="center">
  <img src="assets/eiree_logo.png" width="180" alt="EIREE Logo">
</p>

<p align="center">
  <b>Your Intelligent Digital Companion</b>
</p>

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)
![NLP](https://img.shields.io/badge/NLP-TF--IDF-purple)
![Speech Recognition](https://img.shields.io/badge/Speech-Whisper-green)
![Platform](https://img.shields.io/badge/Platform-Windows-blue)
![Version](https://img.shields.io/badge/Version-1.0-success)

## Overview

EIREE is an intelligent desktop voice assistant that combines Natural Language Processing, Machine Learning, speech recognition, voice synthesis and desktop automation.

The assistant uses a trained intent classification model based on the Amazon MASSIVE dataset to understand natural language commands and execute supported actions through an interactive graphical interface.

## Key Features

- Machine learning-based intent classification across 60 intent classes.
- Voice recognition using OpenAI Whisper.
- Natural voice responses using Edge-TTS.
- Text and voice command support.
- Windows application launching.
- Web search and website navigation.
- Music, jokes, date and time information.
- Basic timer and keyboard automation.
- Interactive conversation and session management.
- Light and dark appearance modes.
- One-click application launcher.

## Application Screenshots

### Dark Mode

![Dark Mode](assets/screenshots/dark_mode.png)

### Light Mode

![Light Mode](assets/screenshots/light_mode.png)

## System Architecture

```mermaid
flowchart TD
    A[User Input] --> B{Input Type}
    B -->|Voice| C[Whisper Speech Recognition]
    B -->|Text| D[Text Command]
    C --> D
    D --> E[Command Processing]
    E --> F{Explicit Command Rule}
    F -->|Match| I[Action Engine]
    F -->|No Match| G[TF-IDF Vectorization]
    G --> H[Linear SVM Intent Classification]
    H --> I
    I --> J[Response Generation]
    J --> K[Graphical Interface]
    J --> L[Edge-TTS Voice Synthesis]
    L --> M[Audio Playback]
```

## Dataset

The project uses the English subset of the Amazon MASSIVE dataset.

| Attribute | Details |
|---|---|
| Dataset | Amazon MASSIVE |
| Language | English — en-US |
| Total utterances | 16,521 |
| Intent classes | 60 |
| Scenarios | 18 |
| Original training samples | 11,514 |
| Cleaned training samples | 11,464 |
| Validation samples | 2,033 |
| Test samples | 2,974 |

The original dataset partitions were preserved. Duplicate and conflicting utterances were removed from the training partition.

Dataset source: [Amazon MASSIVE](https://huggingface.co/datasets/AmazonScience/massive)

## Machine Learning Workflow

1. Dataset acquisition and exploration.
2. Data quality assessment and preprocessing.
3. Exploratory data analysis.
4. Bag of Words and TF-IDF feature extraction.
5. Supervised machine learning model training.
6. Comparative performance evaluation.
7. Model selection using validation macro F1.
8. Independent test evaluation.
9. Model serialization and application integration.

## Model Performance

### Validation Results — TF-IDF

| Model | Accuracy | Macro Precision | Macro Recall | Macro F1 |
|---|---:|---:|---:|---:|
| Logistic Regression | 79.69% | 81.92% | 69.79% | 74.05% |
| Multinomial Naive Bayes | 61.19% | 73.48% | 41.89% | 47.30% |
| Linear SVM | **84.70%** | **84.94%** | **82.60%** | **83.22%** |

### Feature Extraction Comparison

| Feature Extraction | Model | Accuracy | Macro F1 |
|---|---|---:|---:|
| Bag of Words | Logistic Regression | 83.37% | 81.02% |
| TF-IDF | Logistic Regression | 79.69% | 74.05% |
| TF-IDF | Linear SVM | **84.70%** | **83.22%** |

### Final Test Performance

| Metric | Result |
|---|---|
| Selected model | Linear SVM |
| Feature extraction | TF-IDF |
| N-gram range | (1, 2) |
| Test accuracy | **83.96%** |
| Test macro F1 | **82.07%** |

These results represent text-based intent classification performance, not end-to-end speech recognition accuracy.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, WordCloud |
| Machine Learning | Scikit-learn |
| NLP | Bag of Words, TF-IDF, N-grams |
| Speech Recognition | OpenAI Whisper |
| Voice Synthesis | Edge-TTS |
| Audio Processing | SoundDevice, Pygame |
| Desktop Interface | CustomTkinter |
| Automation | PyAutoGUI, Subprocess, Webbrowser |
| Model Serialization | Joblib |
| Development | Jupyter Notebook, Git, GitHub |

## Project Structure

```text
EIREE_AI-Assistant/
├── assets/
│   ├── eiree.ico
│   ├── eiree_logo.png
│   └── screenshots/
│       ├── dark_mode.png
│       └── light_mode.png
├── datasets/
├── saved_models/
│   ├── intent_model.pkl
│   └── vectorizer.pkl
├── Eiree_AI_Assistant.ipynb
├── app.py
├── eiree_backend.py
├── eiree_actions.py
├── eiree_voice.py
├── Launch_EIREE.bat
├── requirements.txt
├── DATASET_ATTRIBUTION.md
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Tanu3010/EIREE_AI-Assistant.git
cd EIREE_AI-Assistant
```

### 2. Create a Conda environment

```bash
conda create -n eiree_ai python=3.12 -y
conda activate eiree_ai
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Launch EIREE

```bash
python app.py
```

Windows users with the configured Anaconda environment can also use `Launch_EIREE.bat`. The launcher path may need adjustment depending on the local Anaconda installation.

Whisper downloads its pretrained model on first use if it is not already cached.

## Example Commands

| Command | Action |
|---|---|
| Hello | Assistant greeting |
| What time is it? | Current date and time |
| Tell me a joke | Joke response |
| Play some music | Open YouTube Music |
| Open calculator | Launch Calculator |
| Open notepad | Launch Notepad |
| Open GitHub | Open GitHub |
| Search for machine learning | Perform a web search |
| Set a timer for 10 seconds | Start a timer |
| Goodbye | End the conversation |

## Reproducing the Machine Learning Workflow

Activate the project environment and open Jupyter Notebook.

```bash
jupyter notebook
```

Open `Eiree_AI_Assistant.ipynb` to explore dataset preprocessing, visualizations, feature extraction, model training and evaluation.

Interactive microphone and application demonstrations are optional.

## Limitations

- Currently optimized for English commands.
- Not all recognized intent classes have implemented actions.
- Speech recognition depends on microphone quality and background noise.
- Voice synthesis requires internet connectivity.
- Desktop automation is Windows-specific.
- Keyboard automation operates on the focused application.
- Timers require the assistant process to remain active.
- Linear SVM does not provide calibrated probability scores.
- Real-world speech recognition accuracy has not been quantitatively evaluated.

## Future Enhancements

- Transformer-based intent classification.
- Multilingual voice interaction.
- Context-aware conversation management.
- Named entity recognition and slot filling.
- Wake-word detection.
- Offline voice synthesis.
- Smart home and IoT integration.
- Retrieval-Augmented Generation.
- Cross-platform support.

## Dataset Attribution

This project uses the Amazon MASSIVE dataset under the Creative Commons Attribution 4.0 International license.

FitzGerald et al. (2022), *MASSIVE: A 1M-Example Multilingual Natural Language Understanding Dataset with 51 Typologically-Diverse Languages.*

Research paper: https://arxiv.org/abs/2204.08582

See [DATASET_ATTRIBUTION.md](DATASET_ATTRIBUTION.md) for additional details.

## Developer

**Tanvi Santosh Kotkar**

GitHub: [Tanu3010](https://github.com/Tanu3010)

---

**EIREE v1.0 — Your Intelligent Digital Companion**
