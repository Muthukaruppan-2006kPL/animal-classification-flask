from flask import Flask, render_template, request
import os
from utils.animal_info import get_animal_info

app = Flask(__name__)

# Upload folder configuration
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def index():
    animal = None
    info = None
    image_url = None

    if request.method == "POST":
        if "animal_image" in request.files:
            file = request.files["animal_image"]

            if file and file.filename != "":
                filename = file.filename.lower()
                save_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
                file.save(save_path)

                # Extract animal name from file
                animal = filename.split(".")[0]

                # Get animal information
                info = get_animal_info(animal)

                # Path for displaying image in HTML
                image_url = f"uploads/{filename}"

    return render_template(
        "index.html",
        animal=animal.capitalize() if animal else None,
        info=info,
        image_url=image_url
    )


if __name__ == "__main__":
    app.run(debug=True)