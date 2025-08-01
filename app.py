from flask import Flask, render_template, request
import os
from pdfminer.high_level import extract_text

app = Flask(__name__)
UPLOAD_FOLDER = 'resumes'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Predefined tech domains and skills
job_domains = {
    'Full Stack Web Developer': ['html', 'css', 'javascript', 'react', 'node', 'express', 'mongodb', 'sql', 'api', 'bootstrap', 'frontend', 'backend'],
    'AI/ML Engineer': ['python', 'machine learning', 'deep learning', 'pandas', 'numpy', 'tensorflow', 'keras', 'nlp', 'scikit', 'matplotlib'],
    'Cloud Engineer': ['aws', 'azure', 'gcp', 'docker', 'kubernetes', 'devops', 'linux', 'terraform', 'cloud'],
    'Cybersecurity': ['network security', 'penetration testing', 'nmap', 'wireshark', 'burp', 'firewall', 'vulnerability', 'malware', 'encryption'],
}

def extract_resume_text(pdf_path):
    try:
        text = extract_text(pdf_path)
        return text.lower()
    except Exception as e:
        return ""

def analyze_resume(text):
    domain_scores = {}
    for domain, skills in job_domains.items():
        match_count = sum(1 for skill in skills if skill in text)
        score = round((match_count / len(skills)) * 100)
        domain_scores[domain] = score

    best_domain = max(domain_scores, key=domain_scores.get)
    overall_score = round(sum(domain_scores.values()) / len(job_domains))

    return {
        "best_domain": best_domain,
        "overall_score": overall_score,
        "domain_scores": domain_scores
    }

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        file = request.files['resume']
        if file and file.filename.endswith('.pdf'):
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            text = extract_resume_text(filepath)
            result = analyze_resume(text)
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
