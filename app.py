from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import sqlite3
import os
from datetime import datetime
import json
import secrets
import requests

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
CORS(app)

# Ollama Configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama2"  # You can change this to mistral, codellama, etc.

# Initialize SQLite Database
def init_db():
    conn = sqlite3.connect('study_buddy.db')
    c = conn.cursor()
    
    # Create notes table
    c.execute('''CREATE TABLE IF NOT EXISTS notes
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  title TEXT NOT NULL,
                  content TEXT NOT NULL,
                  summary TEXT,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    # Create quiz table
    c.execute('''CREATE TABLE IF NOT EXISTS quizzes
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  note_id INTEGER,
                  questions TEXT NOT NULL,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                  FOREIGN KEY (note_id) REFERENCES notes (id))''')
    
    # Create study sessions table
    c.execute('''CREATE TABLE IF NOT EXISTS study_sessions
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  duration INTEGER,
                  completed BOOLEAN,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    # Create achievements table
    c.execute('''CREATE TABLE IF NOT EXISTS achievements
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT NOT NULL,
                  description TEXT,
                  earned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    # Create statistics table
    c.execute('''CREATE TABLE IF NOT EXISTS stats
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  total_notes INTEGER DEFAULT 0,
                  total_quizzes INTEGER DEFAULT 0,
                  total_study_time INTEGER DEFAULT 0,
                  streak_days INTEGER DEFAULT 0,
                  last_study_date TEXT)''')
    
    # Initialize stats if not exists
    c.execute('SELECT COUNT(*) FROM stats')
    if c.fetchone()[0] == 0:
        c.execute('INSERT INTO stats (total_notes, total_quizzes, total_study_time, streak_days) VALUES (0, 0, 0, 0)')
    
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/save-note', methods=['POST'])
def save_note():
    """Save notes to database"""
    try:
        data = request.json
        title = data.get('title', f"Notes - {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        content = data.get('content', '')
        
        if not content:
            return jsonify({'success': False, 'error': 'No content provided'})
        
        # Generate summary using Ollama
        summary = generate_summary_ollama(content)
        
        conn = sqlite3.connect('study_buddy.db')
        c = conn.cursor()
        c.execute('INSERT INTO notes (title, content, summary) VALUES (?, ?, ?)',
                  (title, content, summary))
        note_id = c.lastrowid
        
        # Update stats
        c.execute('UPDATE stats SET total_notes = total_notes + 1')
        
        conn.commit()
        conn.close()
        
        # Check for achievements
        check_achievements()
        
        return jsonify({'success': True, 'note_id': note_id, 'summary': summary})
    except Exception as e:
        print(f"Error saving note: {str(e)}")
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/get-notes', methods=['GET'])
def get_notes():
    """Retrieve all notes"""
    try:
        conn = sqlite3.connect('study_buddy.db')
        c = conn.cursor()
        c.execute('SELECT id, title, content, summary, created_at FROM notes ORDER BY created_at DESC')
        notes = []
        for row in c.fetchall():
            notes.append({
                'id': row[0],
                'title': row[1],
                'content': row[2],
                'summary': row[3],
                'created_at': row[4]
            })
        conn.close()
        return jsonify({'success': True, 'notes': notes})
    except Exception as e:
        print(f"Error getting notes: {str(e)}")
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/delete-note/<int:note_id>', methods=['DELETE'])
def delete_note(note_id):
    """Delete a note"""
    try:
        conn = sqlite3.connect('study_buddy.db')
        c = conn.cursor()
        c.execute('DELETE FROM notes WHERE id = ?', (note_id,))
        c.execute('DELETE FROM quizzes WHERE note_id = ?', (note_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/generate-quiz/<int:note_id>', methods=['POST'])
def generate_quiz(note_id):
    """Generate quiz questions from notes"""
    try:
        conn = sqlite3.connect('study_buddy.db')
        c = conn.cursor()
        c.execute('SELECT content FROM notes WHERE id = ?', (note_id,))
        result = c.fetchone()
        
        if not result:
            conn.close()
            return jsonify({'success': False, 'error': 'Note not found'})
        
        content = result[0]
        questions = generate_quiz_questions_ollama(content)
        
        c.execute('INSERT INTO quizzes (note_id, questions) VALUES (?, ?)',
                  (note_id, json.dumps(questions)))
        quiz_id = c.lastrowid
        
        # Update stats
        c.execute('UPDATE stats SET total_quizzes = total_quizzes + 1')
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'quiz_id': quiz_id, 'questions': questions})
    except Exception as e:
        print(f"Error generating quiz: {str(e)}")
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/save-session', methods=['POST'])
def save_session():
    """Save study session"""
    try:
        data = request.json
        duration = data.get('duration', 25)
        completed = data.get('completed', False)
        
        conn = sqlite3.connect('study_buddy.db')
        c = conn.cursor()
        c.execute('INSERT INTO study_sessions (duration, completed) VALUES (?, ?)',
                  (duration, completed))
        
        # Update stats
        if completed:
            c.execute('UPDATE stats SET total_study_time = total_study_time + ?', (duration,))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/get-stats', methods=['GET'])
def get_stats():
    """Get user statistics"""
    try:
        conn = sqlite3.connect('study_buddy.db')
        c = conn.cursor()
        c.execute('SELECT total_notes, total_quizzes, total_study_time, streak_days FROM stats')
        row = c.fetchone()
        
        stats = {
            'total_notes': row[0] if row else 0,
            'total_quizzes': row[1] if row else 0,
            'total_study_time': row[2] if row else 0,
            'streak_days': row[3] if row else 0
        }
        
        conn.close()
        return jsonify({'success': True, 'stats': stats})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/get-achievements', methods=['GET'])
def get_achievements():
    """Get earned achievements"""
    try:
        conn = sqlite3.connect('study_buddy.db')
        c = conn.cursor()
        c.execute('SELECT name, description, earned_at FROM achievements ORDER BY earned_at DESC')
        achievements = []
        for row in c.fetchall():
            achievements.append({
                'name': row[0],
                'description': row[1],
                'earned_at': row[2]
            })
        conn.close()
        return jsonify({'success': True, 'achievements': achievements})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

def check_achievements():
    """Check and award achievements"""
    try:
        conn = sqlite3.connect('study_buddy.db')
        c = conn.cursor()
        
        # Get current stats
        c.execute('SELECT total_notes, total_quizzes, total_study_time FROM stats')
        stats = c.fetchone()
        
        achievements = []
        
        # First Note
        if stats[0] == 1:
            achievements.append(('First Steps', 'Created your first note!'))
        
        # 10 Notes
        if stats[0] == 10:
            achievements.append(('Note Master', 'Created 10 notes!'))
        
        # First Quiz
        if stats[1] == 1:
            achievements.append(('Quiz Beginner', 'Completed your first quiz!'))
        
        # 1 Hour Study
        if stats[2] >= 60:
            achievements.append(('Study Champion', 'Studied for 1 hour!'))
        
        # Insert new achievements
        for name, desc in achievements:
            c.execute('SELECT COUNT(*) FROM achievements WHERE name = ?', (name,))
            if c.fetchone()[0] == 0:
                c.execute('INSERT INTO achievements (name, description) VALUES (?, ?)', (name, desc))
        
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error checking achievements: {str(e)}")

def generate_summary_ollama(text):
    """Generate summary using Ollama"""
    try:
        prompt = f"Summarize the following notes in 2-3 concise sentences, highlighting key points:\n\n{text}"
        
        response = requests.post(OLLAMA_URL, json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        })
        
        if response.status_code == 200:
            result = response.json()
            return result.get('response', 'Summary generated successfully.')
        else:
            return "Summary: " + text[:200] + "..."
    except Exception as e:
        print(f"Ollama error: {str(e)}")
        return "Summary: " + text[:200] + "..."

def generate_quiz_questions_ollama(text):
    """Generate quiz questions using Ollama"""
    try:
        prompt = f"""Based on the following notes, generate 5 multiple-choice questions. 
Format each question as JSON with this exact structure:
{{"question": "question text", "options": ["A) option1", "B) option2", "C) option3", "D) option4"], "correct": 0}}

Notes: {text}

Return ONLY a JSON array of 5 questions, nothing else."""

        response = requests.post(OLLAMA_URL, json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        })
        
        if response.status_code == 200:
            result = response.json()
            response_text = result.get('response', '')
            
            # Try to parse JSON from response
            try:
                # Find JSON array in response
                start = response_text.find('[')
                end = response_text.rfind(']') + 1
                if start != -1 and end > start:
                    json_text = response_text[start:end]
                    questions = json.loads(json_text)
                    return questions[:5]  # Return max 5 questions
            except:
                pass
        
        # Fallback questions
        return generate_fallback_questions(text)
        
    except Exception as e:
        print(f"Ollama quiz error: {str(e)}")
        return generate_fallback_questions(text)

def generate_fallback_questions(text):
    """Generate simple fallback questions"""
    words = text.split()
    sample = ' '.join(words[:50]) if len(words) > 50 else text
    
    return [
        {
            "question": "What is the main topic of these notes?",
            "options": [
                "A) Review the notes carefully",
                "B) Study the content thoroughly", 
                "C) Understand the key concepts",
                "D) All of the above"
            ],
            "correct": 3
        },
        {
            "question": f"According to the notes: {sample[:100]}...",
            "options": [
                "A) Requires further study",
                "B) Needs more review",
                "C) Check your notes",
                "D) Review the material"
            ],
            "correct": 0
        },
        {
            "question": "What should you focus on from these notes?",
            "options": [
                "A) Key concepts and definitions",
                "B) Important examples",
                "C) Main ideas and principles",
                "D) All of the above"
            ],
            "correct": 3
        },
        {
            "question": "How can you best learn this material?",
            "options": [
                "A) Regular review and practice",
                "B) Creating summaries",
                "C) Teaching others",
                "D) All of the above"
            ],
            "correct": 3
        },
        {
            "question": "What's the best next step after reviewing?",
            "options": [
                "A) Practice with examples",
                "B) Create flashcards",
                "C) Take practice quizzes",
                "D) All of the above"
            ],
            "correct": 3
        }
    ]

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🧠 AI STUDY BUDDY - Starting Server")
    print("="*60)
    print(f"📝 Using Ollama Model: {OLLAMA_MODEL}")
    print(f"🔗 Ollama URL: {OLLAMA_URL}")
    print(f"🌐 Server: http://localhost:5000")
    print("="*60 + "\n")
    app.run(debug=True, port=5000)