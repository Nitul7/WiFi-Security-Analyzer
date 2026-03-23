from flask import Flask, render_template, jsonify
from scanner import scan_wifi

app = Flask(__name__)

def analyze_security(encryption):
    if encryption.lower() == "open":
        return "Critical Risk"
    elif "wep" in encryption.lower():
        return "Weak Security"
    elif "wpa2" in encryption.lower():
        return "Secure"
    elif "wpa" in encryption.lower():
        return "Moderate Security"
    else:
        return "Unknown"


def analyze_signal(signal):
    if signal > -50:
        return "Strong (Safe)"
    elif signal > -70:
        return "Medium"
    else:
        return "Weak (Risk)"


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/scan")
def scan():
    networks = scan_wifi()  # scan all networks
    for net in networks:    # calculate risk
        net["risk"] = analyze_security(net["encryption"])
    return jsonify(networks)  # send to frontend


if __name__ == "__main__":
    app.run(debug=True)