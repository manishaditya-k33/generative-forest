import io
import random

from flask import Flask, render_template, request, send_file

from forest import make_forest
from tree import SEASONS

app = Flask(__name__)


def chosen_season():
    season = request.args.get("season", "autumn")
    return season if season in SEASONS else "autumn"


@app.route("/")
def home():
    # the seed is the forest's ID: the same seed always draws the same forest
    seed = random.randint(1, 999999)
    return render_template("index.html", seasons=SEASONS,
                           season=chosen_season(), seed=seed)


@app.route("/forest.png")
def forest_png():
    season = chosen_season()
    seed = request.args.get("seed", 1, type=int)
    random.seed(seed)
    image = make_forest(season)
    random.seed()

    buffer = io.BytesIO()          # keep the PNG in memory, not on disk
    image.save(buffer, "PNG")
    buffer.seek(0)
    return send_file(buffer, mimetype="image/png",
                     download_name=f"forest_{season}_{seed}.png",
                     as_attachment="download" in request.args)


if __name__ == "__main__":
    app.run(debug=True)
