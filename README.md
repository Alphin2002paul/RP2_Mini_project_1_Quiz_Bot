# Python Quiz Web Application

A modern, interactive quiz application built with Flask that allows users to answer multiple-choice questions and receive detailed feedback with explanations.

## Features

- 🎯 **Interactive Quiz**: Answer 5+ multiple-choice questions
- 🎲 **Randomized Questions**: Questions are shuffled for unique experiences
- 📊 **Instant Scoring**: Get your score and percentage immediately
- 💡 **Detailed Explanations**: Learn from comprehensive answer explanations
- 🔄 **Retry Functionality**: Take the quiz as many times as you want
- 📱 **Responsive Design**: Works perfectly on desktop and mobile devices
- ✨ **Modern UI**: Beautiful, intuitive interface with smooth animations
- 🛡️ **Error Handling**: Graceful handling of invalid inputs and edge cases

## Screenshots

The application features:
- **Homepage**: Welcome screen with quiz information and features
- **Quiz Interface**: Clean question display with progress tracking
- **Results Page**: Score display with performance feedback
- **Answer Review**: Detailed explanations for all questions

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Quick Start

1. **Clone or download the project**
   ```bash
   # If you have git installed
   git clone <repository-url>
   cd quiz_app
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   Navigate to `http://127.0.0.1:5000` or `http://localhost:5000`

### Alternative Setup (Virtual Environment)

For better dependency management, use a virtual environment:

```bash
# Create virtual environment
python -m venv quiz_env

# Activate it
# On Windows:
quiz_env\Scripts\activate
# On macOS/Linux:
source quiz_env/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

## Project Structure

```
quiz_app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/            # HTML templates
│   ├── base.html        # Base template with common elements
│   ├── home.html        # Homepage template
│   ├── quiz.html        # Quiz question template
│   ├── results.html     # Results page template
│   └── answers.html     # Detailed answers template
└── static/
    └── style.css        # CSS styling and animations
```

## How to Use

1. **Start the Quiz**: Click "Start Quiz" on the homepage
2. **Answer Questions**: Select your answer and click "Submit Answer"
3. **View Results**: See your score and performance feedback
4. **Review Answers**: Click "View Detailed Answers" to see explanations
5. **Retry**: Click "Take Quiz Again" to start over

## Quiz Content

The application includes questions covering:
- General Knowledge (Geography, History)
- Programming Concepts (Python, Web Development)
- Mathematics and Logic
- Technology and Computer Science

## Technical Features

### Backend (Flask)
- **Session Management**: Tracks quiz progress and answers
- **Input Validation**: Handles invalid inputs gracefully
- **Error Handling**: Comprehensive error management
- **Question Randomization**: Shuffles questions for variety

### Frontend (HTML/CSS)
- **Responsive Design**: Mobile-first approach
- **Modern UI**: Clean, professional interface
- **Interactive Elements**: Hover effects and smooth transitions
- **Accessibility**: Semantic HTML and keyboard navigation

### Security Features
- **Input Sanitization**: Validates all user inputs
- **Session Security**: Secure session management
- **Error Boundaries**: Prevents application crashes

## Customization

### Adding New Questions
Edit the `QUESTIONS` list in `app.py`:

```python
{
    'id': 8,
    'question': 'Your question here?',
    'options': ['Option A', 'Option B', 'Option C', 'Option D'],
    'correct': 0,  # Index of correct answer (0-3)
    'explanation': 'Explanation of the correct answer.'
}
```

### Styling Changes
Modify `static/style.css` to customize:
- Colors and themes
- Fonts and typography
- Layout and spacing
- Animations and transitions

### Quiz Settings
In `app.py`, you can modify:
- Number of questions per quiz
- Question selection logic
- Scoring system
- Session timeout

## Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Change the port in app.py
   app.run(debug=True, port=5001)
   ```

2. **Module not found errors**
   ```bash
   # Ensure Flask is installed
   pip install Flask
   ```

3. **Template not found**
   - Ensure `templates/` folder exists
   - Check file names match exactly

### Getting Help

If you encounter issues:
1. Check the console for error messages
2. Ensure all dependencies are installed
3. Verify Python version compatibility
4. Check file permissions

## Development

### Running in Development Mode
```bash
# Enable debug mode for auto-reload
python app.py
```

### Adding Features
- New question types
- User authentication
- Database integration
- Advanced analytics
- Multi-language support

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

---

**Happy Quizzing! 🎉**

