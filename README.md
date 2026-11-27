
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
![Streamlit](https://img.shields.io/badge/Web-Streamlit-red)
![Desktop](https://img.shields.io/badge/Desktop-Windows-blue)
![Version](https://img.shields.io/badge/Version-1.0-success)

[![Live Demo](https://img.shields.io/badge/Live_Demo-Launch_EIREE-7C3AED?style=for-the-badge&logo=streamlit&logoColor=white)](https://eiree-ai.streamlit.app/)

## Overview

EIREE is an intelligent AI voice assistant that combines Natural Language Processing, Machine Learning, speech recognition, voice synthesis and automation.

The assistant uses a trained intent classification model based on the Amazon MASSIVE dataset to understand natural language commands and execute supported actions.

EIREE provides two interactive interfaces:

- **Desktop Application:** A Windows-based graphical assistant built using CustomTkinter.
- **Web Application:** A browser-based assistant built using Streamlit, with support for local execution and cloud deployment.

Both applications share the same trained machine learning backend without requiring additional model training.

## 🌐 Live Application

Experience EIREE directly in your browser without
installing Python or downloading the source code.

**Live Demo:** https://eiree-ai.streamlit.app/

Features:
- Text and voice-based interaction
- Machine learning-powered intent recognition
- Intelligent voice responses
- Light and dark themes
- Interactive quick commands

Hosted on Streamlit Community Cloud.

Note: Microphone permission is required for voice
interaction. Initial loading may take some time.

## Key Features

- Machine learning-based classification across 60 intent classes.
- Hybrid rule-based and machine learning command processing.
- Speech recognition using OpenAI Whisper.
- Natural voice responses using Edge-TTS.
- Text and voice command support.
- Website navigation and web search.
- Music, jokes, date and time information.
- Interactive conversation and session management.
- Light and dark appearance modes.
- Spoken welcome and goodbye messages.
- Optimized playback of pre-generated voice responses.
- Configurable voice responses.

### Desktop Application

- Windows application launching.
- Basic keyboard automation.
- Timer functionality.
- Interactive CustomTkinter interface.
- One-click application launcher.

### Web Application

- Browser-based Streamlit interface.
- Microphone recording through the browser.
- Integrated speech recognition and synthesis.
- Quick command shortcuts.
- Automatic website navigation in local mode.
- Clickable website links for cloud compatibility.
- Hidden response audio player.
- Continue, Stop and New Session controls.
- Pre-generated welcome, goodbye and welcome-back audio.
- Separate web deployment dependencies.

## Application Screenshots
### Web Application — Dark Mode

![Web Dark Mode](assets/screenshots/web_dark_mode.png)

### Web Application — Light Mode

![Web Light Mode](assets/screenshots/web_light_mode.png)

### Desktop — Dark Mode

![Desktop Dark Mode](assets/screenshots/dark_mode.png)

### Desktop — Light Mode

![Desktop Light Mode](assets/screenshots/light_mode.png)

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
    I --> J{Application Mode}
    J -->|Desktop| K[Desktop Actions]
    J -->|Web| L[Web Actions]
    K --> M[Response Generation]
    L --> M
    M --> N[Graphical Interface]
    M --> O{Voice Response}
    O -->|Fixed Message| P[Pre-generated Audio]
    O -->|Dynamic Message| Q[Edge-TTS Synthesis]
    P --> R[Audio Playback]
    Q --> R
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
9. Model serialization.
10. Desktop application integration.
11. Streamlit web application integration.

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

The serialized model and vectorizer are shared by both the desktop and web applications.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, WordCloud |
| Machine Learning | Scikit-learn |
| NLP | Bag of Words, TF-IDF, N-grams |
| Speech Recognition | OpenAI Whisper, PyTorch |
| Voice Synthesis | Edge-TTS |
| Audio Processing | SoundDevice, Pygame, SciPy |
| Desktop Interface | CustomTkinter |
| Web Interface | Streamlit |
| Automation | PyAutoGUI, Subprocess, Webbrowser |
| Model Serialization | Joblib |
| Development | Jupyter Notebook, Git, GitHub |

## Project Structure

```text
EIREE_AI-Assistant/
├── .streamlit/
│   └── config.toml
├── assets/
│   ├── eiree.ico
│   ├── eiree_logo.png
│   ├── welcome.mp3
│   ├── goodbye.mp3
│   ├── welcome_back.mp3
│   └── screenshots/
│       ├── dark_mode.png
│       └── light_mode.png
├── datasets/
├── results/
├── visualizations/
├── saved_models/
│   ├── intent_model.pkl
│   └── vectorizer.pkl
├── web/
│   ├── streamlit_app.py
│   └── requirements.txt
├── Eiree_AI_Assistant.ipynb
├── app.py
├── streamlit_app.py
├── eiree_backend.py
├── eiree_actions.py
├── eiree_voice.py
├── eiree_web_actions.py
├── eiree_web_voice.py
├── Launch_EIREE.bat
├── requirements.txt
├── requirements_web.txt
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

## Running the Desktop Application

### Install desktop dependencies

```bash
python -m pip install -r requirements.txt
```

### Launch EIREE

```bash
python app.py
```

Windows users with the configured Anaconda environment can also use `Launch_EIREE.bat`.

The launcher path may require adjustment depending on the local Anaconda installation.

## Running the Web Application

### Install web dependencies

```bash
python -m pip install -r requirements_web.txt
```

### Start EIREE in local mode

Using Windows PowerShell:

```powershell
$env:EIREE_LOCAL_MODE = "true"
streamlit run streamlit_app.py
```

Open the local application:

http://localhost:8501

Local mode enables automatic website opening through the system browser.

### Test cloud-compatible mode

```powershell
$env:EIREE_LOCAL_MODE = "false"
streamlit run web/streamlit_app.py --server.port 8502
```

Open:

http://localhost:8502

Cloud mode avoids launching browsers or desktop applications on the server.

Automatic browser-side navigation is subject to browser security policies. Clickable website links remain available.

## Cloud Deployment

The web application is structured for deployment on Streamlit Community Cloud.

Deployment configuration:

| Setting | Value |
|---|---|
| Repository | Tanu3010/EIREE_AI-Assistant |
| Branch | main |
| Entry point | web/streamlit_app.py |
| Python version | 3.12 |
| Web dependencies | web/requirements.txt |

Cloud deployment and resource compatibility must be verified before publishing a live application URL.

Whisper downloads its pretrained model on first use if it is not already cached.

## Voice Response Optimization

Frequently used voice responses are stored as pre-generated audio assets.

| Audio Asset | Purpose |
|---|---|
| welcome.mp3 | Initial introduction |
| goodbye.mp3 | Session termination |
| welcome_back.mp3 | Session continuation |

This eliminates repeated online speech-generation requests for fixed messages.

Dynamic responses continue to use Edge-TTS.

If a pre-generated audio file is unavailable, the application falls back to dynamic speech synthesis.

## Example Commands

| Command | Desktop | Web |
|---|---|---|
| Hello | Greeting | Greeting |
| What time is it? | Date and time | Date and time |
| Tell me a joke | Joke response | Joke response |
| Play some music | Music navigation | YouTube Music |
| Open calculator | Windows Calculator | Online calculator |
| Open notepad | Launch Notepad | Desktop-only |
| Open YouTube | Website navigation | Website navigation |
| Open GitHub | Website navigation | Website navigation |
| Open Instagram | Action-dependent | Website navigation |
| Search for machine learning | Web search | Web search |
| Set a timer for 10 seconds | Start timer | Not implemented |
| Stop session | Session control | Session control |

Website navigation in cloud mode may require clicking the generated link.

## Reproducing the Machine Learning Workflow

Activate the project environment and install the required machine learning and notebook dependencies.

```bash
python -m pip install -r requirements.txt
python -m pip install notebook
jupyter notebook
```

Open `Eiree_AI_Assistant.ipynb` to explore:

- Dataset preprocessing.
- Exploratory data analysis.
- Data visualizations.
- Feature extraction.
- Model training.
- Comparative model evaluation.
- Final test performance.
- Model serialization.
- Desktop and web application integration.

Interactive microphone and application demonstrations are optional.

The applications can run using the saved model artifacts without executing the notebook or retraining the model.

## Limitations

- Currently optimized for English commands.
- Not all 60 recognized intent classes have implemented actions.
- Speech recognition depends on microphone quality and background noise.
- Dynamic voice synthesis requires internet connectivity.
- Desktop automation is Windows-specific.
- Keyboard automation operates on the focused application.
- Timers require the desktop assistant process to remain active.
- Linear SVM does not provide calibrated probability scores.
- Real-world speech recognition accuracy has not been quantitatively evaluated.
- Cloud-based website navigation is subject to browser security restrictions.
- Automatic audio playback may be restricted by browser policies.
- Whisper model initialization may introduce first-use latency.
- Cloud execution depends on available memory and computational resources.
- Local desktop applications cannot be directly controlled from the hosted web application.
- Spoken goodbye messages are triggered through session controls rather than browser-tab closure.

## Future Enhancements

- Transformer-based intent classification.
- Multilingual voice interaction.
- Context-aware conversation management.
- Named entity recognition and slot filling.
- Wake-word detection.
- Offline voice synthesis.
- Smart home and IoT integration.
- Retrieval-Augmented Generation.
- Cross-platform desktop support.
- Lightweight speech recognition for cloud environments.
- Improved browser-side interaction and accessibility.

## Dataset Attribution

This project uses the Amazon MASSIVE dataset under the Creative Commons Attribution 4.0 International license.

FitzGerald et al. (2022), *MASSIVE: A 1M-Example Multilingual Natural Language Understanding Dataset with 51 Typologically-Diverse Languages.*

Research paper: https://arxiv.org/abs/2204.08582

See [DATASET_ATTRIBUTION.md](DATASET_ATTRIBUTION.md) for additional details.

## Developer

**Tanvi Santosh Kotkar**

GitHub: [Tanu3010](https://github.com/Tanu3010)

---

**EIREE — Your Intelligent Digital Companion**

