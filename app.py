from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Data soal dan jawaban
QUESTIONS = {
    'q1': {'prompt': 'Hasil dari 5 + 3 adalah:', 'answer': '8'},
    'q2': {'prompt': 'Ibukota Indonesia adalah:', 'answer': 'Jakarta'},
    'q3': {'prompt': 'Framework Python untuk web adalah (salah satu):', 'answer': 'Flask'},
    # Tambahkan lebih banyak soal di sini
}

@app.route('/', methods=['GET', 'POST'])
def worksheet():
    if request.method == 'POST':
        # Mendapatkan jawaban dari formulir POST
        user_answers = {}
        for q_id in QUESTIONS:
            user_answers[q_id] = request.form.get(q_id, '').strip()

        # Menghitung skor
        score = 0
        total_questions = len(QUESTIONS)
        
        # Logika penilaian
        for q_id, data in QUESTIONS.items():
            correct_answer = data['answer'].lower()
            user_answer = user_answers.get(q_id, '').lower()
            
            if user_answer == correct_answer:
                score += 1

        # Meneruskan hasil ke halaman hasil
        return redirect(url_for('result', score=score, total=total_questions))

    # Tampilkan halaman worksheet saat metode GET
    return render_template('worksheet.html', questions=QUESTIONS)

@app.route('/result')
def result():
    # Mendapatkan skor dari URL parameter
    score = request.args.get('score', 0, type=int)
    total = request.args.get('total', 0, type=int)
    percentage = (score / total) * 100 if total else 0

    return render_template('result.html', score=score, total=total, percentage=percentage)

if __name__ == '__main__':
    # Set debug=True agar server otomatis restart saat ada perubahan kode
    app.run(debug=True)