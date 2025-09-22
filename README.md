# Roadmap Generator App

A simple terminal-based application that generates personalized learning roadmaps for any topic using Groq API and LangChain.

## Features

- 🗺️ Generate comprehensive learning roadmaps for any topic
- 📚 Structured learning paths with prerequisites, beginner to advanced levels
- 🛠️ Practical project suggestions and resource recommendations
- ⏱️ Estimated timelines for learning
- 💻 Simple terminal interface

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up your Groq API key:**
   - Get your API key from [Groq Console](https://console.groq.com/)
   - Edit the `.env` file and replace `your_groq_api_key_here` with your actual API key

3. **Run the application:**
   ```bash
   python roadmap_app.py
   ```

## Usage

1. Run the app and enter any topic you want to learn
2. The app will generate a detailed roadmap including:
   - Prerequisites
   - Learning progression (Beginner → Intermediate → Advanced)
   - Practical projects
   - Resources and tools
   - Timeline estimates

3. Type `quit` or `exit` to end the program

## Examples

Try asking for roadmaps for topics like:
- "Machine Learning"
- "Web Development"
- "Data Science"
- "Mobile App Development"
- "Cybersecurity"
- "Digital Marketing"

## Requirements

- Python 3.7+
- Groq API key
- Internet connection