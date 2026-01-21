import flask
import sqlite3
from flask import render_template, request, redirect

app = flask.Flask(__name__)
conn = sqlite3.connect("switchingsides.db")
conn.commit()
conn.close()


def run_file_on_db(filename: str):
    db = sqlite3.connect("switchingsides.db")
    cur = db.cursor()
    with open(filename) as file:
        cur.executescript(file.read())
        ret = cur.fetchall()
        cur.close()
        db.commit()
        db.close()
        return ret

def run_single_on_db(filename: str, *args, **kwargs):
    db = sqlite3.connect("switchingsides.db")
    cur = db.cursor()
    with open(filename) as file:
        com = file.read()
        print(com, dict(kwargs))
        cur.execute(com, dict(kwargs))
        ret = cur.fetchall()
        cur.close()
        db.commit()
        db.close()
        return ret

if len(run_file_on_db("checkExists.sql")) == 0:
    run_file_on_db("databaseinit.sql")

@app.route("/")
def homepage():
    '''Heterosexuality is a sin - ReviGAYcions 9:11'''
    return render_template('twink or twin.html')

@app.route("/gays")
def muscular_men():
    return render_template("gays.html")

@app.route("/gals")
def gasslight_gatekeep_gurlboss():
    return render_template("gal 2 electric boogalloo.html")

@app.route("/gals/submit", methods=["POST"])
def serve_cunt():
    name = request.form["name"]
    alias = request.form["alias"]
    style = request.form["style"]
    notes = request.form["notes"]
    run_single_on_db("insert_DIVAS.sql",
                     name=name,
                     alias=alias,
                     style=style,
                     notes=notes)
    print("shitty mc fuck")
    return redirect("/we_have_served_cunt")

@app.route("/gays/submit", methods=["POST"])
def slay_like_a_beast():
    name = request.form["name"]
    alias = request.form["stagename"]
    style = request.form["vibe"]
    limits = request.form["comfort"]
    photo = 1 if "photograph" in request.form else 0
    run_single_on_db("inserthomosexual.sql",
                     name=name,
                     alias=alias,
                     style=style,
                     limits=limits,
                     photo=photo)
    return redirect("/we_have_served_cunt")


@app.route("/we_have_served_cunt")
def thanks_for_serving():
    return render_template("ty gurboss xx.html")
