
from flask import Flask, request, jsonify, render_template
import re

app = Flask(__name__)

FAQ = {
    'admissions': "Admissions open from June 1 to July 31. Visit the admissions office or our website for the application form.",
    'deadline': "Important deadlines are posted on the student portal. If you tell me which deadline (admissions, fee payment, assignments) I can give the exact date.",
    'fees': "Tuition and fee information is available on the finance section of the portal. For immediate help, contact the finance office at finance@example.edu.",
    'timetable': "You can download the semester timetable from the student portal under 'Academics -> Timetable'. Which course or year do you want the timetable for?",
    'library': "The library is open Monday–Friday 9:00–18:00 and Saturday 10:00–16:00. You can reserve books through the library portal.",
    'contact': "General enquiries: +1-555-0100, email: info@example.edu. For student support, email support@example.edu.",
}

KEYWORDS = {
    'admissions': ['admission', 'apply', 'application', 'entrance'],
    'deadline': ['deadline', 'due', 'last date', 'cutoff'],
    'fees': ['fee', 'tuition', 'payment', 'fees'],
    'timetable': ['timetable', 'schedule', 'class time', 'schedule'],
    'library': ['library', 'books', 'reserve', 'borrow'],
    'contact': ['contact', 'phone', 'email', 'reach'],
}

def find_intent(message: str):
    msg = message.lower()
    for intent, keywords in KEYWORDS.items():
        for kw in keywords:
            if kw in msg:
                return intent
    if re.search(r"\b(hello|hi|hey)\b", msg):
        return 'greeting'
    if re.search(r"\b(thanks|thank you)\b", msg):
        return 'thanks'
    return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json() or {}
    message = data.get('message', '')
    intent = find_intent(message)

    if intent == 'greeting':
        reply = 'Hello! I am the Student Help Desk bot. How can I help you today? (e.g., admissions, fees, timetable)'
    elif intent == 'thanks':
        reply = 'You\'re welcome! Anything else I can help with?'
    elif intent in FAQ:
        reply = FAQ[intent]
    else:
        if re.search(r"\b(when|date|day)\b", message.lower()):
            reply = "Could you please say which event or deadline you mean? (admissions, fee payment, assignment)"
        else:
            reply = ("Sorry, I couldn't find that. Try asking about admissions, fees, timetable, library, or contact info. "
                     "If you want, type 'help' to see example questions.")

    return jsonify({'reply': reply})

if __name__ == '__main__':
    app.run(debug=True)
