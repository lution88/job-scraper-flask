# BLUEPRINT | DONT EDIT

import json

from flask import Flask, redirect, render_template, request, send_file

from file import save_file

app = Flask("JobScraper")


def load_jobs():
    with open("jobs.json", "r") as f:
        return json.load(f)


# /BLUEPRINT


# 👇🏻 YOUR CODE 👇🏻:

app = Flask("JobScrapper")

db = {}


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/search")
def search():
    keyword_job = []
    keyword = request.args.get("keyword")
    if keyword == None or keyword == "" or keyword is None:
        return redirect("/")
    keyword = keyword.lower()

    jobs = load_jobs()
    for job in jobs:
        for key, value in job.items():
            key = key.lower()
            value = value.lower()
            if key not in ["title"]:
                continue
            if keyword in value:
                keyword_job.append(job)

    if keyword not in db:
        db[keyword] = keyword_job
    print(db)
    return render_template("search.html", keyword=keyword, keyword_job=keyword_job)


@app.route("/export")
def export():
    keyword = request.args.get("keyword")
    if keyword == None or keyword == "" or keyword is None:
        return redirect("/")

    keyword = keyword.lower()

    if keyword not in db:
        return redirect(f"/search?keyword={keyword}")

    save_file(keyword, db[keyword])
    return send_file(f"{keyword}.csv", as_attachment=True)


# /YOUR CODE


# BLUEPRINT | DONT EDIT

if __name__ == "__main__":
    app.run()

# /BLUEPRINT
