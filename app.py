from flask import Flask, render_template, request, redirect, url_for, session, flash
import random

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Quiz questions data
QUESTIONS = [
    {
        'id': 1,
        'question': 'What is the capital of France?',
        'options': ['London', 'Berlin', 'Paris', 'Madrid'],
        'correct': 2,
        'explanation': 'Paris is the capital and largest city of France.'
    },
    {
        'id': 2,
        'question': 'Which programming language is known for its simplicity and readability?',
        'options': ['Java', 'Python', 'C++', 'Assembly'],
        'correct': 1,
        'explanation': 'Python is widely known for its simple and readable syntax.'
    },
    {
        'id': 3,
        'question': 'What does HTML stand for?',
        'options': ['HyperText Markup Language', 'High Tech Modern Language', 'Home Tool Markup Language', 'Hyperlink and Text Markup Language'],
        'correct': 0,
        'explanation': 'HTML stands for HyperText Markup Language.'
    },
    {
        'id': 4,
        'question': 'Which of the following is NOT a Python data type?',
        'options': ['List', 'Dictionary', 'Array', 'Tuple'],
        'correct': 2,
        'explanation': 'Array is not a built-in Python data type, though it can be used with NumPy.'
    },
    {
        'id': 5,
        'question': 'What is the result of 2 + 2 * 3?',
        'options': ['8', '12', '10', '6'],
        'correct': 0,
        'explanation': 'Following order of operations: 2 + (2 * 3) = 2 + 6 = 8'
    },
    {
        'id': 6,
        'question': 'Which HTTP method is used to retrieve data from a server?',
        'options': ['POST', 'PUT', 'GET', 'DELETE'],
        'correct': 2,
        'explanation': 'GET is used to retrieve data from a server.'
    },
    {
        'id': 7,
        'question': 'What is the file extension for Python files?',
        'options': ['.py', '.python', '.pyt', '.pyc'],
        'correct': 0,
        'explanation': 'Python files use the .py extension.'
    }
]

@app.route('/')
def home():
    """Homepage with quiz introduction"""
    return render_template('home.html')

@app.route('/start_quiz')
def start_quiz():
    """Start a new quiz session"""
    # Shuffle questions for variety
    session['questions'] = random.sample(QUESTIONS, min(5, len(QUESTIONS)))
    session['current_question'] = 0
    session['score'] = 0
    session['answers'] = []
    return redirect(url_for('quiz'))

@app.route('/quiz')
def quiz():
    """Display current question"""
    if 'questions' not in session:
        flash('Please start a new quiz first!', 'error')
        return redirect(url_for('home'))
    
    current_q = session['current_question']
    questions = session['questions']
    
    if current_q >= len(questions):
        return redirect(url_for('results'))
    
    question = questions[current_q]
    return render_template('quiz.html', question=question, question_num=current_q + 1, total_questions=len(questions))

@app.route('/submit_answer', methods=['POST'])
def submit_answer():
    """Process user's answer and move to next question"""
    if 'questions' not in session:
        flash('Please start a new quiz first!', 'error')
        return redirect(url_for('home'))
    
    # Get user's answer
    try:
        user_answer = int(request.form.get('answer'))
    except (ValueError, TypeError):
        flash('Please select an answer!', 'error')
        return redirect(url_for('quiz'))
    
    # Validate answer range
    current_q = session['current_question']
    questions = session['questions']
    question = questions[current_q]
    
    if user_answer < 0 or user_answer >= len(question['options']):
        flash('Invalid answer selection!', 'error')
        return redirect(url_for('quiz'))
    
    # Store answer
    session['answers'].append({
        'question_id': question['id'],
        'user_answer': user_answer,
        'correct_answer': question['correct'],
        'is_correct': user_answer == question['correct']
    })
    
    # Update score
    if user_answer == question['correct']:
        session['score'] += 1
    
    # Move to next question
    session['current_question'] += 1
    
    return redirect(url_for('quiz'))

@app.route('/results')
def results():
    """Display quiz results"""
    if 'questions' not in session:
        flash('Please start a new quiz first!', 'error')
        return redirect(url_for('home'))
    
    questions = session['questions']
    answers = session['answers']
    score = session['score']
    total = len(questions)
    percentage = (score / total) * 100 if total > 0 else 0
    
    # Prepare results with explanations
    results_data = []
    for i, answer in enumerate(answers):
        question = questions[i]
        results_data.append({
            'question': question['question'],
            'user_answer': question['options'][answer['user_answer']],
            'correct_answer': question['options'][answer['correct_answer']],
            'is_correct': answer['is_correct'],
            'explanation': question['explanation']
        })
    
    return render_template('results.html', 
                         results=results_data, 
                         score=score, 
                         total=total, 
                         percentage=percentage)

@app.route('/restart')
def restart():
    """Restart the quiz"""
    session.clear()
    return redirect(url_for('start_quiz'))

@app.route('/show_answers')
def show_answers():
    """Show detailed answers after quiz completion"""
    if 'questions' not in session:
        flash('Please complete a quiz first!', 'error')
        return redirect(url_for('home'))
    
    questions = session['questions']
    answers = session['answers']
    
    # Prepare detailed answers
    detailed_results = []
    for i, answer in enumerate(answers):
        question = questions[i]
        detailed_results.append({
            'question': question['question'],
            'options': question['options'],
            'user_answer': answer['user_answer'],
            'correct_answer': answer['correct_answer'],
            'is_correct': answer['is_correct'],
            'explanation': question['explanation']
        })
    
    return render_template('answers.html', results=detailed_results)

if __name__ == '__main__':
    app.run(debug=True)
