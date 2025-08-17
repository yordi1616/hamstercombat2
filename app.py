from flask import Flask, render_template, request, make_response, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    # ነጥቡን ከ browser'ህ ላይ ካለ cookie እናነባለን
    current_score = int(request.cookies.get('score', 0))
    return render_template('index.html', score=current_score)

@app.route('/click', methods=['POST'])
def click():
    # ነጥቡን ከ cookie እናነባለን እና አንድ እንጨምርበታለን
    current_score = int(request.cookies.get('score', 0))
    current_score += 1
    
    # አሁን አዲሱን ነጥብ ወደ browser'ህ መልሰን እንልካለን
    response = make_response(redirect(url_for('index')))
    response.set_cookie('score', str(current_score))
    
    return response

if __name__ == '__main__':
    app.run(debug=True)
