from flask import Flask, render_template
import json

app = Flask(__name__)

# ---- CUSTOMIZE THESE ----
HER_NAME = "MY BELOVED PRINCESS CIAAAAAAAA💓💓💓💓💓💓💓"
YOUR_NAME = "YOUR GREATEST LOVER AND EX VANDRA"

# Add as many messages as you like. Each one appears on its own screen
# with a "Next" button, in the order listed here.
MESSAGES = [
   "Hai ciaaa maaaf aku ga bisa long text kemarin , jujur aku ga kuat sebenernya buat pisah dari kamu ",
    "tapi keadaan yang memaksa kita buat berpisah , aku ga mau kita asing karena aku bener bener sayang banget sama kamu , jujur aku masih belum nyerah buat perjuangin kamu ",
    "kamu udah buat aku bener bener bahagia selama ini dan aku pengen itu terus ada , aku pengen terus jadi pasangan kamu ciaaaa, tapi aku juga ga pengen mimpi kamu jadi korban ke egoisan aku "
    "sejujurnya untuk hubungan ini aku rela jadi kekasih bayangan kamu , kalo kamu berubah pikiran kabarin aku ya karena aku masih berharap sama kamu, kemungkinan besar hati aku bakal nutup setelah ini buat orang lain selain kamu "
    "mungkin selama kita pisah ini kita masih bisa jadi teman baik , jangan unfoll ig aku ya, aku pengen kita ga asing , mungkin saat ini kita nurut kata abang kamu aja buat berteman , dan mungkin ada kesempatan buat aku jadi pasangan kamu lagi setelah ini.\n\n"
    "akhir kata , Cia aku sayang kamuuu cintaaa kamuuu gaakan berubah , aku mohon jangan kaya orang asing ya , aku masih pengen ngedate meski hanya teman , LOOOOOOOOVEEEEEEEEEEEEE YOUUUUUUUUUUUU 💓💓💓💓💓💓💓💓💓."
]
# --------------------------


@app.route("/")
def confession():
    return render_template(
        "confession.html",
        her_name=HER_NAME,
        your_name=YOUR_NAME,
        messages_json=json.dumps(MESSAGES),
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
