from flask import Flask, render_template, request
import os

app = Flask(__name__)

def generate(d):
    hooks=[f"Still dealing with the same old problem? Meet {d['product']}.",
           f"{d['audience']}, here's something worth checking out: {d['product']}.",
           f"Before you scroll, here's one way {d['product']} could help."]
    script=[
    ("0–5 sec",hooks[0],"Creator opens with direct-to-camera pattern interrupt."),
    ("5–15 sec",f"If you're {d['audience'].lower()}, this may sound familiar. {d['facts']}","Show a relatable everyday situation."),
    ("15–30 sec",f"That's where {d['product']} comes in. {d['objective']}.","Show the product or service using approved footage."),
    ("30–40 sec","Check the details and see whether it fits your needs.","Show one verified feature with readable on-screen text."),
    ("40–45 sec",d['cta'],"End card with a clear call to action.")]
    calendar=[("Day 1","Teaser hook","Create curiosity around the audience problem."),
    ("Day 2","Problem-led Reel","Show a relatable use case."),
    ("Day 3","Feature carousel","Explain one verified feature."),
    ("Day 4","Creator story","Use a clearly labelled illustrative experience."),
    ("Day 5","FAQ short","Answer common questions using approved facts."),
    ("Day 6","Behind the scenes","Show how the service works."),
    ("Day 7","Recap and CTA","Summarise value and next step.")]
    checks=["Verify every product claim against approved brand facts.","Check tone and audience fit.",
    "Keep dialogue separate from visual directions.","Check current platform and sponsorship rules.",
    "Remove prohibited phrases and unsupported guarantees.","Obtain human approval before publishing."]
    return hooks,script,calendar,checks
@app.route("/",methods=["GET","POST"])
def home():
    result=None; error=None
    if request.method=="POST":
        d={k:request.form.get(k,"").strip() for k in ["product","audience","platform","tone","objective","facts","restrictions","cta"]}
        if not d["product"] or not d["audience"] or not d["facts"]: error="Product, audience and verified product facts are required."
        else: result=generate(d)
    return render_template("index.html",result=result,error=error)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
