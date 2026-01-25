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

@app.route('/reset')
def reset():
    run_file_on_db("databaseinit.sql")
    return "successfully reset"

@app.route("/")
# noinspection SpellCheckingInspection
def homepage():
    """Heterosexuality is a sin - ReviGAYcions 9:11"""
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
            run_single_on_db("getRankFromboy.sql", queen=femboy[2]),
            key=lambda x: x[0])

        FEMBOY_OOOOH_YEAH = tinder_for_tgirls.GlamGal(femboy[2])
        FEMBOY_OOOOH_YEAH.set_preferences(sanitise_preferences(rankings))
        possibly_not_gay.append(FEMBOY_OOOOH_YEAH)

    for divaaaaaa in run_single_on_db("getGals.sql"):
        rankings = sorted(
            run_single_on_db("getRankTo(y)boy.sql", diva=divaaaaaa[2]),
            key=lambda x: x[0]
        )

        NOT_A_FEMBOY = tinder_for_tgirls.Femboy(divaaaaaa[2])
        NOT_A_FEMBOY.set_preferences(sanitise_preferences(rankings))
        homosexuals.append(NOT_A_FEMBOY)

    tinder_for_tgirls.match_preference_names_with_objects_snake_case_demo(homosexuals, possibly_not_gay)

    namerionos = tinder_for_tgirls.generate_pairings(possibly_not_gay, homosexuals)

    return namerionos

@app.route("/setpairs")
def set_pairings():
    pairings = get_pairings()
    for pair in pairings:
        run_single_on_db("proposals.sql", diva=pair[0], queen=pair[1])
    return "all righty then motherfucker we are good to go"

@app.route("/twin/where/have/you/been")
# noinspection SpellCheckingInspection
def twinnamon_roll():
    things = "✨💅💎👑👠💖💕🌟💄💋🥂🍾💃🕺👗👔"
    official_pairs_diva = run_single_on_db("iMarriage.sql")
    pairs_string = [f"{random.choice(things)} {pair[0]} + {pair[1]} {random.choice(things)}"
                    for pair in official_pairs_diva]

    return render_template("two_body_problem.html", pairs=pairs_string)

def sanitise_preferences(pairs):
    return list( i for _, i in pairs)

@app.route("/partner-info", methods=["GET", "POST"])
def partner_info():
    if request.method == "GET":
        things = "✨💅💎👑👠💖💕🌟💄💋🥂🍾💃🕺👗👔"
        names = [gal[0] for gal in run_single_on_db("getGals.sql")] + \
                [gay[0] for gay in run_single_on_db("getGays.sql")]

        names_but_they_slay_harder = \
            (homiesexual + random.choice(things) for homiesexual in names)

        quarterzip = zip(names, names_but_they_slay_harder)
        return render_template("where_is_my_husband.html", names=quarterzip)
    elif request.method == "POST":
        gender = "gals" if request.form["name"] in [gal[0] for gal in
                                                    run_single_on_db(
                                                        "getGals.sql")] else "gays"
        return redirect(f"/{gender}/{request.form['name']}/partner")

    return "go fuck yourself"

@app.route("/<gender>/<name>/partner")
def hubby(gender, name):
    if gender == "gays":
        # woman
        partner_shii = run_single_on_db("getGal.sql", name=name)[0]

        return render_template("slayyyyyy.html", name=partner_shii[0],
                               alias=partner_shii[1], style=partner_shii[2],
                               notes=partner_shii[3])
    elif gender == "gals":
        # man :vomit:
        husband = run_single_on_db("adopt_a_homosexual.sql", name=name)[0]
        limits = husband[3].split("\n")
        if len(limits) == 1 and limits[0] == "":
            limits = []
        photoconsent = husband[4] == 1

        return render_template("MMMMMEEEEENNNNNN.html", name=husband[0], alias=husband[1],
                               style=husband[2], limits=limits, photoconsent=photoconsent)

