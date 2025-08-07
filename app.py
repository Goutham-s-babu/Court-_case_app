from flask import Flask, render_template, request
from scraper import scrape_case
from db import init_db, log_query

app = Flask(__name__)
init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        case_type = request.form['case_type']
        case_no = request.form['case_no']
        year = request.form['year']

        result, raw = scrape_case(case_type, case_no, year)

        if result:
            log_query(case_type, case_no, year, raw)
            return render_template('index.html', result=result)
        else:
            return render_template('index.html', error="No data found or site not reachable.")
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)