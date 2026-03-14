from flask import Flask,request,jsonify
app=Flask(__name__)

@app.route("/convert",methods=["POST"])
def convert():
    try:
        data=request.get_json()
        rs=data["rs"]
        rate=0.012
        dollar=rs*rate
        return jsonify({"dollar":dollar})
    except Exception as e:
        return jsonify({"error":str(e)}),400

if __name__=="__main__":
    app.run(debug=True, port=8796)