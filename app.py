from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():

    student_name = request.form['student_name']
    maths = float(request.form['maths'])
    science = float(request.form['science'])
    english = float(request.form['english'])

    total = maths + science + english
    mean = total / 3
    percentage = (total / 300) * 100

    if percentage >= 90:
        remark = "Excellent"
    elif percentage >= 70:
        remark = "Very Good"
    elif percentage >= 65:
        remark = "Good"
    elif percentage >= 35:
        remark = "Pass"
    else:
        remark = "Fail"

    return render_template(
        'result.html',
        student_name=student_name,
        total=total,
        mean=round(mean, 2),
        percentage=round(percentage, 2),
        remark=remark
    )

if __name__ == '__main__':
    app.run(debug=True)
