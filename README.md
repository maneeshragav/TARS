# TARS: Multimodal Cinema Intelligence Suite 🎬🤖

**TARS** (Transcendental Analysis & Reasoning System) is a multimodal AI pipeline designed to "understand" movies the way humans do. It integrates Computer Vision, Audio Processing, and Large Language Models (LLMs) to analyze scene dynamics, emotional arcs, and dialogue.

## 🚀 Project Overview
This project processes raw video files to extract deep insights through three specialized layers:
1. **Visual Layer:** Shot detection and action recognition using OpenCV & VideoMAE.
2. **Audio Layer:** Speech-to-Text and soundtrack analysis using OpenAI Whisper.
3. **Reasoning Layer:** Contextual scene understanding and metadata generation using Llama 3 / Gemma 2.

## 🛠️ Tech Stack
- **Languages:** Python 3.11+
- **AI/ML:** PyTorch, TensorFlow, Hugging Face Transformers
- **Video/Audio:** OpenCV, PySceneDetect, Whisper
- **Data Engineering:** ChromaDB (Vector Search), Pandas, NumPy

## 📈 Roadmap & Progress
- [x] **Phase 1: Foundation** - Project architecture and data pipeline setup.
- [ ] **Phase 2: Video Intelligence** - Implementing threshold-based scene segmentation.
- [ ] **Phase 3: Audio Transcription** - Diarization and speech-to-text integration.
- [ ] **Phase 4: Multimodal Fusion** - LLM-based reasoning and emotional arc mapping.
- [ ] **Phase 5: Deployment** - Interactive Dashboard via Streamlit.

## 📁 Structure
- `/src`: Modular Python scripts for each AI layer.
- `/data`: Sample movie trailers (Inception, Spider-Man, Cars).
- `/notebooks`: Experimental research and model benchmarking.

## 📊 Current Progress
- **Phase 1 (Complete):** Implemented content-aware scene detection.
- **Test Case (Inception):** Detected 76 distinct scenes with a threshold of 27.0.
- **Status:** Moving to Phase 2 (Audio Extraction).