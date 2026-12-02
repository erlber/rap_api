from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api")
def hent_data():
    return jsonify({"melding": "Haoollo fra min pi"})


@app.route("/api/elev")
def hent_elev():
    return jsonify({"epost": "erlber@kvn.no"})
    
    
app.run(host="0.0.0.0", port=8000, debug=True)
