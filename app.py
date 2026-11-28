from flask import Flask, render_template, jsonify, request
import json
from pathlib import Path

app = Flask(__name__)
DATA_FILE = Path(__file__).parent / "data" / "sample_bill.json"

# This prototype deliberately works without API keys or internet access.
# The sample data and language strings are local to the repository.
LANGUAGES = {
    "en": "English",
    "te": "తెలుగు",
    "kn": "ಕನ್ನಡ",
    "hi": "हिन्दी",
    "ta": "தமிழ்",
}

EXPLANATIONS = {
    "en": {
        "heading": "Your bill explained",
        "intro": "Here is a simple explanation of your bill.",
        "items": "You bought {count} items.",
        "total": "The total amount is {total} rupees.",
        "check": "Please check that the items and total match your purchase.",
        "empty": "No items were found in this bill."
    },
    "te": {
        "heading": "మీ బిల్లు వివరణ",
        "intro": "మీ బిల్లు గురించి సులభమైన వివరణ ఇది.",
        "items": "మీరు {count} వస్తువులు కొనుగోలు చేశారు.",
        "total": "మొత్తం {total} రూపాయలు.",
        "check": "వస్తువులు మరియు మొత్తం మీ కొనుగోలుకు సరిపోతున్నాయో చూడండి.",
        "empty": "ఈ బిల్లులో వస్తువులు లేవు."
    },
    "kn": {
        "heading": "ನಿಮ್ಮ ಬಿಲ್ ವಿವರ",
        "intro": "ನಿಮ್ಮ ಬಿಲ್‌ನ ಸರಳ ವಿವರಣೆ ಇಲ್ಲಿದೆ.",
        "items": "ನೀವು {count} ವಸ್ತುಗಳನ್ನು ಖರೀದಿಸಿದ್ದೀರಿ.",
        "total": "ಒಟ್ಟು ಮೊತ್ತ {total} ರೂಪಾಯಿ.",
        "check": "ವಸ್ತುಗಳು ಮತ್ತು ಮೊತ್ತ ನಿಮ್ಮ ಖರೀದಿಗೆ ಸರಿಹೊಂದುತ್ತವೆಯೇ ಪರಿಶೀಲಿಸಿ.",
        "empty": "ಈ ಬಿಲ್‌ನಲ್ಲಿ ಯಾವುದೇ ವಸ್ತುಗಳು ಕಂಡುಬಂದಿಲ್ಲ."
    },
    "hi": {
        "heading": "आपके बिल की जानकारी",
        "intro": "यह आपके बिल का आसान विवरण है।",
        "items": "आपने {count} वस्तुएँ खरीदी हैं।",
        "total": "कुल राशि {total} रुपये है।",
        "check": "कृपया जाँचें कि वस्तुएँ और कुल राशि आपकी खरीद से मेल खाते हैं।",
        "empty": "इस बिल में कोई वस्तु नहीं मिली।"
    },
    "ta": {
        "heading": "உங்கள் ரசீது விளக்கம்",
        "intro": "உங்கள் ரசீதின் எளிய விளக்கம் இதோ.",
        "items": "நீங்கள் {count} பொருட்களை வாங்கியுள்ளீர்கள்.",
        "total": "மொத்தம் {total} ரூபாய்.",
        "check": "பொருட்களும் மொத்தத் தொகையும் உங்கள் வாங்குதலுடன் பொருந்துகிறதா எனச் சரிபார்க்கவும்.",
        "empty": "இந்த ரசீதில் பொருட்கள் இல்லை."
    }
}

def load_bill():
    """Read the bundled sample bill."""
    with DATA_FILE.open(encoding="utf-8") as file:
        return json.load(file)

def make_explanation(language, bill):
    """Build a readable and speakable explanation using local strings."""
    text = EXPLANATIONS.get(language, EXPLANATIONS["en"])
    count = len(bill.get("items", []))
    total = bill.get("total", 0)
    if count == 0:
        return " ".join([text["heading"], text["empty"]])
    return " ".join([
        text["heading"],
        text["intro"],
        text["items"].format(count=count),
        text["total"].format(total=total),
        text["check"]
    ])

@app.route("/")
def home():
    bill = load_bill()
    return render_template(
        "index.html",
        bill=bill,
        languages=LANGUAGES,
        explanations=EXPLANATIONS
    )

@app.route("/api/bill")
def bill_api():
    return jsonify(load_bill())

@app.route("/api/explanation", methods=["POST"])
def explanation_api():
    payload = request.get_json(silent=True) or {}
    language = payload.get("language", "en")
    if language not in LANGUAGES:
        language = "en"
    bill = load_bill()
    return jsonify({
        "language": language,
        "language_name": LANGUAGES[language],
        "explanation": make_explanation(language, bill),
        "item_count": len(bill.get("items", [])),
        "total": bill.get("total", 0),
        "mode": "offline-demo"
    })

@app.route("/health")
def health():
    return jsonify({"status": "ok", "app": "BoloBill"})

if __name__ == "__main__":
    # 0.0.0.0 is required so Docker's published port can reach Flask.
    app.run(host="0.0.0.0", port=5000, debug=False)
