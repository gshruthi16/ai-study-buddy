# 🧠 AI Study Buddy - Complete Setup Guide (Ollama Powered!)

Your personal AI-powered study assistant with voice notes, smart summaries, quiz generation, and focus mode - **now powered by Ollama (100% FREE & LOCAL!)** 🚀

## 📋 Features

✅ **Live Voice Notes** - Speak and it converts to text in real-time  
✅ **AI Summaries** - Automatic note summarization using Ollama (FREE!)  
✅ **Smart Quizzes** - Generate quiz questions from your notes  
✅ **Focus Mode** - Pomodoro timer with motivational quotes & progress bar  
✅ **Beautiful UI** - Cozy brown study café theme with animations  
✅ **Statistics Dashboard** - Track your progress with real-time stats  
✅ **Achievements System** - Unlock achievements as you study  
✅ **Confetti Celebrations** - Visual rewards for milestones  
✅ **Floating Particles** - Ambient background animations  

## 🚀 Step-by-Step Setup

### Step 1: Install Ollama (FREE AI - No API Keys Needed!)

**Mac:**
```bash
# Download and install from: https://ollama.ai
# Or use brew:
brew install ollama
```

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
Download from: https://ollama.ai/download

### Step 2: Start Ollama and Download Model

```bash
# Start Ollama service
ollama serve

# In a NEW terminal, pull the llama2 model (or any model you prefer)
ollama pull llama2

# Other great models you can try:
# ollama pull mistral
# ollama pull codellama
# ollama pull phi
```

**Keep Ollama running in the background!** 🔥

### Step 3: Create Project Folder on Desktop

Open a NEW terminal and run:

```bash
cd Desktop
mkdir ai-study-buddy
cd ai-study-buddy
```

### Step 4: Set Up Project Structure

Create the necessary folders:

```bash
mkdir templates
```

### Step 5: Create Files

Create these 4 files with the content from the artifacts:

1. **app.py** - Main Flask backend
2. **templates/index.html** - Frontend interface
3. **requirements.txt** - Python dependencies
4. **README.md** - This guide

You can create files using:
```bash
touch app.py requirements.txt README.md
touch templates/index.html
```

Then **copy the code from each artifact** into the respective files.

### Step 6: Set Up Python Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate it (Mac/Linux)
source venv/bin/activate

# OR Activate it (Windows)
venv\Scripts\activate
```

### Step 7: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 8: Run the Application

```bash
python app.py
```

You should see:
```
============================================================
🧠 AI STUDY BUDDY - Starting Server
============================================================
📝 Using Ollama Model: llama2
🔗 Ollama URL: http://localhost:11434/api/generate
🌐 Server: http://localhost:5000
============================================================
```

Open your browser and go to: **http://localhost:5000**

## 🎮 How to Use

### 📝 Taking Notes
1. Click **"Start Recording"** to use voice input (browser will ask for mic permission)
2. Speak clearly - your words appear in real-time in the live transcript box
3. Click **"Stop Recording"** when done
4. Click **"Save Notes"** to save and get AI summary from Ollama
5. Watch your stats increase! 📊

### 🧠 Focus Mode
1. Select a time duration (25, 45, 60, or 90 minutes)
2. Click **"Start Focus"** to begin countdown
3. Watch the progress bar and get motivational quotes
4. Browser notifications when time's up
5. Earn achievements for study time! 🏆

### 📚 Quiz Yourself
1. Click **"Quiz Me"** button on any saved note
2. Ollama AI generates quiz questions automatically
3. Select your answers by clicking options
4. Click **"Submit Answers"** to see your score
5. Get confetti for high scores! 🎉

### 📊 Track Your Progress
- **Total Notes** - Number of notes you've created
- **Quizzes Taken** - How many quizzes you've completed
- **Study Minutes** - Total focus time accumulated
- **Day Streak** - Consecutive days of studying

## 🎨 New Features Added

### ✨ Animations & Effects
- **Floating Particles** - Ambient background animation
- **Confetti Celebrations** - Visual rewards for achievements
- **Card Hover Effects** - Smooth 3D transformations
- **Button Ripple Effects** - Interactive click feedback
- **Smooth Transitions** - All elements animate smoothly
- **Progress Bar** - Visual timer countdown
- **Pulse Effects** - Live recording indicators

### 🏆 Achievement System
- **First Steps** - Create your first note
- **Note Master** - Create 10 notes
- **Quiz Beginner** - Complete your first quiz
- **Study Champion** - Study for 1 hour
- **Quiz Master** - Score 80% or higher on a quiz

### 📈 Statistics Dashboard
- Real-time tracking of all your activities
- Visual stat cards with hover effects
- Click on stats to interact

### 🎯 Enhanced Quiz System
- Better question generation with Ollama
- Visual feedback for correct/incorrect answers
- Score percentage display
- Emoji reactions based on performance

## 🐙 Push to GitHub

### Step 9: Initialize Git

```bash
# Initialize git repository
git init

# Create .gitignore file
echo "venv/" >> .gitignore
echo "*.db" >> .gitignore
echo "__pycache__/" >> .gitignore
echo "*.pyc" >> .gitignore

# Add all files
git add .

# Make first commit
git commit -m "Initial commit: AI Study Buddy with Ollama"
```

### Step 10: Create GitHub Repository

1. Go to [GitHub](https://github.com)
2. Click **"New Repository"**
3. Name it: `ai-study-buddy`
4. Don't initialize with README (we already have one)
5. Click **"Create Repository"**

### Step 11: Push to GitHub

```bash
# Add remote repository (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/ai-study-buddy.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## 🔧 Troubleshooting

### Ollama Connection Error
```bash
# Make sure Ollama is running:
ollama serve

# Test if it's working:
curl http://localhost:11434/api/generate -d '{
  "model": "llama2",
  "prompt": "Hello"
}'
```

### Microphone Not Working
- Grant microphone permissions in your browser (click Allow when prompted)
- Try using Chrome or Edge (best browser support)
- Make sure no other app is using the microphone

### Notes Not Saving
- Check if `study_buddy.db` file was created in your project folder
- Check terminal for error messages
- Make sure Flask is running without errors

### Quiz Not Generating
- Ensure Ollama is running (`ollama serve`)
- Check if model is downloaded (`ollama list`)
- Look at terminal for Ollama API errors
- Try a different model: Edit `app.py` line 14 to `OLLAMA_MODEL = "mistral"`

### Port Already in Use
```bash
# Change port in app.py last line:
app.run(debug=True, port=5001)  # Use different port
```

## 📦 Project Structure

```
ai-study-buddy/
├── app.py                  # Flask backend with Ollama integration
├── requirements.txt        # Python dependencies (simplified!)
├── README.md              # This guide
├── study_buddy.db         # SQLite database (auto-created)
├── templates/
│   └── index.html         # Enhanced frontend with animations
└── venv/                  # Virtual environment (ignored by git)
```

## 🎨 What's New in This Version

### 🤖 Ollama Integration
- **100% FREE** - No API keys or costs
- **Runs Locally** - Your data stays on your computer
- **Fast** - No internet latency
- **Private** - Complete privacy for your notes
- **Multiple Models** - Switch between llama2, mistral, phi, etc.

### 🎭 Enhanced UI/UX
- Floating particle background
- Confetti celebrations for achievements
- Progress bar for timer
- Smooth animations on all elements
- Hover effects with 3D transforms
- Ripple button effects
- Status messages with icons

### 📊 New Features
- Statistics dashboard
- Achievement system
- Delete notes functionality
- Better error handling
- Real-time updates
- Better quiz question generation

## 🚀 Performance Tips

1. **Faster Responses**: Use smaller models like `phi` or `mistral`
```bash
ollama pull phi
# Then edit app.py line 14: OLLAMA_MODEL = "phi"
```

2. **Better Quality**: Use larger models like `llama2:13b`
```bash
ollama pull llama2:13b
# Then edit app.py line 14: OLLAMA_MODEL = "llama2:13b"
```

3. **GPU Acceleration**: Ollama automatically uses your GPU if available

## 🎯 Why This Project Is Amazing

Perfect for showcasing to recruiters:
- **Full-stack development** (Python Flask + HTML/CSS/JS)
- **AI/ML integration** (Ollama LLM)
- **Real-time processing** (Speech Recognition API)
- **Database management** (SQLite)
- **RESTful API design** (Flask routes)
- **Modern UI/UX** (Animations, responsive design)
- **Privacy-focused** (Local AI, no external APIs)
- **Achievement systems** (Gamification)
- **Data visualization** (Stats dashboard)

## 📝 Customization

### Change AI Model
Edit `app.py` line 14:
```python
OLLAMA_MODEL = "mistral"  # or "phi", "codellama", etc.
```

### Change Color Theme
Edit `templates/index.html` colors in the `<style>` section:
```css
background: linear-gradient(135deg, #YOUR_COLOR1, #YOUR_COLOR2, #YOUR_COLOR3);
```

### Add More Achievements
Edit `app.py` in the `check_achievements()` function

### Change Timer Durations
Edit `templates/index.html` in the timer-options section

## 🆘 Getting Help

If you encounter issues:
1. Check that Ollama is running: `ollama list`
2. Check browser console: Press F12 → Console tab
3. Check Flask terminal for error messages
4. Ensure all files are saved with correct names
5. Try restarting both Ollama and Flask

## 🎓 What You Learned

By building this project, you've learned:
- Flask web framework
- Speech Recognition API
- Ollama AI integration
- SQLite database
- JavaScript animations
- RESTful API design
- Full-stack development
- User authentication patterns (ready to add!)

## 🚀 Next Steps / Future Enhancements

- [ ] User authentication & profiles
- [ ] Export notes to PDF
- [ ] Spaced repetition algorithm
- [ ] Study groups & collaboration
- [ ] Mobile app version
- [ ] Cloud sync (optional)
- [ ] More achievement types
- [ ] Study statistics graphs
- [ ] Flashcard mode
- [ ] Dark mode toggle

## 📝 License

MIT License - Feel free to use and modify!

## 💪 Credits

Built with ❤️ and powered by:
- **Ollama** - Local AI models
- **Flask** - Python web framework  
- **Speech Recognition** - Voice input
- **SQLite** - Database
- **Font Awesome** - Icons
- **Animate.css** - Animations

---

**Happy Studying! 📚🎓**

Remember: "The expert in anything was once a beginner!" 💪