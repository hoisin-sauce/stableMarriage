import flask
import sqlite3
import random
import tinder_for_tgirls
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
        cur.execute(com, dict(kwargs))
        ret = cur.fetchall()
        cur.close()
        db.commit()
        db.close()
        return ret

try:
    run_file_on_db("checkExists.sql")
except sqlite3.OperationalError:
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

@app.route("/<gender>/<whoami>/submitChoices", methods=["POST", "GET"])
def be_aggressively_gay(gender, whoami):
    if request.method == "POST":
        if gender == "gays":

            ranks = request.form["ranked_preferences"].split("```") + \
                     random.sample(request.form["unranked_preferences"].split("```"),
                                   len(request.form["unranked_preferences"].split("```")))

            if not ranks[0]:
                del ranks[0]

            if not ranks[-1]:
                del ranks[-1]

            for i, gurl in enumerate(ranks):
                run_single_on_db("insertRank.sql", queen=whoami,
                                 diva=gurl, rank=i, fromDiva=0)
            print("redirect")
            return redirect("/")

        if gender == "gals":
            ranks = request.form["ranked_preferences"].split("```") + \
                    random.sample(
                        request.form["unranked_preferences"].split("```"),
                        len(request.form["unranked_preferences"].split("```")))

            if not ranks[0]:
                del ranks[0]

            if not ranks[-1]:
                del ranks[-1]

            for i, femboy in enumerate(ranks):
                run_single_on_db("insertRank.sql", queen=femboy,
                                 diva=whoami, rank=i, fromDiva=1)

            return redirect("/we_have_served_cunt")

    if gender == "gays":
        gals = run_single_on_db("getGals.sql")

        names = (gal[0] for gal in gals)
        aliases = {gal[0]:gal[1] for gal in gals}

        return render_template("divaaaas.html", names=names, gender=gender,
                               aliases=aliases, whoami=whoami)

    if gender == "gals":
        gals = run_single_on_db("getGays.sql")

        names = (gal[0] for gal in gals)
        aliases = {gal[0]: gal[1] for gal in gals}

        return render_template("divaaaas.html", names=names, gender=gender,
                               aliases=aliases, whoami=whoami)

    return redirect("/we_have_served_cunt")

@app.route("/whoiam", methods=["POST", "GET"])
def coming_out():
    if request.method == "GET":
        things = "✨💅💎👑👠💖💕🌟💄💋🥂🍾💃🕺👗👔"
        names = [gal[0] for gal in run_single_on_db("getGals.sql")] + \
                [gay[0] for gay in run_single_on_db("getGays.sql")]

        names_but_they_slay_harder = \
            (homiesexual + random.choice(things) for homiesexual in names)

        quarterzip = zip(names, names_but_they_slay_harder)
        return render_template("this meee.html", names=quarterzip)
    elif request.method == "POST":
        gender = "gals" if request.form["name"] in [gal[0] for gal in run_single_on_db("getGals.sql")] else "gays"
        return redirect(f"/{gender}/{request.form['name']}/submitChoices")

    return "go fuck yourself"

def get_pairings():
    homosexuals:  list[tinder_for_tgirls.Femboy] = list()
    possibly_not_gay: list[tinder_for_tgirls.GlamGal] = list()

    # create the femboy
    # get the cunts level of serving for each of the suspected queers
    # shove that in preferences (lower index better)
    # shave the fucker in the list then we all gucci
    # repeat for the sex that isnt fembooys then done

    for femboy in run_single_on_db("getGays.sql"):
        # row id is femboy[2] -- because i said so bitch
        # get the rankings for this femboy
        rankings = sorted(
            run_single_on_db("getRankFromboy.sql", (femboy[2],)),
            key=lambda x: x[2])

        FEMBOY_OOOOH_YEAH = tinder_for_tgirls.Femboy(femboy[0])
        FEMBOY_OOOOH_YEAH.set_preferences(rankings)
        homosexuals.append(FEMBOY_OOOOH_YEAH)

    for divaaaaaa in run_single_on_db("getGals.sql"):
        rankings = sorted(
            run_single_on_db("getRankTo(y)boy.sql", (divaaaaaa[2],)),
            key=lambda x: x[2]
        )

        NOT_A_FEMBOY = tinder_for_tgirls.GlamGal(divaaaaaa[0])
        NOT_A_FEMBOY.set_preferences(rankings)
        possibly_not_gay.append(NOT_A_FEMBOY)

    tinder_for_tgirls.match_preference_names_with_objects_snake_case_demo(homosexuals, possibly_not_gay)

    namerionos = tinder_for_tgirls.generate_pairings(possibly_not_gay, homosexuals)

    return namerionos
