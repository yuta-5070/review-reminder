from flask import Flask, send_from_directory, request, redirect, url_for, render_template, jsonify
import os
import uuid
from review_class import ReviewObject
from datetime import date, timedelta
from data import save_review, load_records, save_records
app = Flask(__name__)

# アップロードされたファイルを保存するディレクトリ
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# 許可するファイルの拡張子
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

#アップロード処理
@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        # ファイルがリクエストに含まれているかを確認
        if 'file' not in request.files:
            return redirect(request.url)
        
        file = request.files['file']

        # ファイルが選択されているかを確認
        if file.filename == '':
            return redirect(request.url)

        # 許可されたファイル形式かを確認
        if file and allowed_file(file.filename):
            extension = file.filename.rsplit('.', 1)[1].lower()
            filename = uuid.uuid4().hex + '.' + extension
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            review = ReviewObject(filename)
            save_review(review)
            return redirect(url_for('upload_file'))
    
    return render_template('index.html')

@app.route('/api/reviews/today')
def today_reviews():
    today = date.today()
    due_records = []

    for record in load_records():
        if record.get('completed'):
           continue
        stage = record['stage']
        remind_day = date.fromisoformat(record['remind_days'][stage])

        if remind_day <= today:
            due_records.append(record)

    return jsonify(due_records)    

@app.route('/api/reviews/answer', methods=['POST'])
def answer_review():
    data = request.get_json()
    filename = data.get('filename')
    answer = data.get('answer')

    records = load_records()

    for record in records:
        if record['filename'] == filename:
            if answer:
                if record['stage'] < 3:
                    record['stage'] += 1
                    gaps = [2, 4, 7]
                    next_date = date.today()

                    for next_stage in range(record['stage'], 4):
                       next_date += timedelta(days=gaps[next_stage - 1])
                       record['remind_days'][next_stage] = next_date.isoformat()
                else:
                   record['completed'] = True
            else:
                review = ReviewObject(filename)
                record['posted_date'] = review.posted_date.isoformat()
                record['remind_days'] = [
                    day.isoformat() for day in review.remind_day
                ]
                record['stage'] = 0
                record['completed'] = False

            save_records(records)
            return jsonify({'ok': True, 'record': record})

    return jsonify({'ok': False, 'error': 'record not found'}), 404

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)