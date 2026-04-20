import os
from datetime import datetime

from flask import Flask, render_template, request

from interpretations import (
    BASIC_NUMBER_INTERPRETATIONS,
    CHALDEAN_INTERPRETATIONS,
    LIFE_PATH_INTERPRETATIONS,
)
from numerology import (
    calculate_basic_number,
    calculate_chaldean_name_number,
    calculate_life_path_number,
)


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    form_data = {"full_name": "", "date_of_birth": ""}

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        date_of_birth = request.form.get("date_of_birth", "").strip()
        form_data = {"full_name": full_name, "date_of_birth": date_of_birth}

        if not full_name or not date_of_birth:
            error = "Please enter both your full name and date of birth."
        else:
            try:
                parsed_date = datetime.strptime(date_of_birth, "%Y-%m-%d").date()
                basic_number = calculate_basic_number(parsed_date)
                life_path_number = calculate_life_path_number(parsed_date)
                chaldean_name_number = calculate_chaldean_name_number(full_name)
                result = {
                    "full_name": full_name,
                    "date_of_birth": parsed_date.strftime("%B %d, %Y"),
                    "basic_number": basic_number,
                    "basic_interpretation": BASIC_NUMBER_INTERPRETATIONS.get(
                        basic_number,
                        "This number reflects your natural instinctive style and everyday personality.",
                    ),
                    "life_path_number": life_path_number,
                    "life_path_interpretation": LIFE_PATH_INTERPRETATIONS.get(
                        life_path_number,
                        "This number highlights a unique path of growth and self-discovery.",
                    ),
                    "chaldean_name_number": chaldean_name_number,
                    "chaldean_interpretation": CHALDEAN_INTERPRETATIONS.get(
                        chaldean_name_number,
                        "This name vibration points to a unique blend of personality and potential.",
                    ),
                }
            except ValueError:
                error = "Please enter a valid full name and date of birth."

    return render_template("index.html", result=result, error=error, form_data=form_data)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
