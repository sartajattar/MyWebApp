from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# तिने निवडलेली माहिती इथे सेव्ह होईल
date_responses = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/save-date', methods=['POST'])
def save_date():
    data = request.json
    selected_date = data.get('date')
    selected_food = data.get('food')
    secret_note = data.get('note')
    
    response_entry = {
        "date": selected_date,
        "food": ", ".join(selected_food) if isinstance(selected_food, list) else selected_food,
        "note": secret_note
    }
    
    date_responses.append(response_entry)
    
    print("\n----------------------------------------")
    print("🎉 ANU CONFIRMED THE DATE! 🎉")
    print(f"📅 Date & Time : {selected_date}")
    print(f"😋 Food Menu   : {response_entry['food']}")
    print(f"💌 Secret Note  : {secret_note}")
    print("----------------------------------------\n")
    
    return jsonify({"status": "success", "message": "Date successfully planned!"})

# तुमच्यासाठी खास Admin Page (http://127.0.0.1:5000/admin)
@app.route('/admin')
def admin():
    return f"""
    <div style="font-family: Arial; padding: 30px; background: #fff0f3; min-height: 100vh;">
        <h1 style="color: #d63384;">❤️ Anu's Date Responses (Sartaj's Admin Panel)</h1>
        <hr>
        <div style="margin-top: 20px;">
            {''.join([f'''
                <div style="background: white; padding: 20px; margin-bottom: 15px; border-radius: 10px; border-left: 5px solid #d63384; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">
                    <p style="font-size: 18px;">📅 <strong>Selected Date:</strong> {res['date']}</p>
                    <p style="font-size: 18px;">🍕 <strong>Food Selected:</strong> {res['food']}</p>
                    <p style="font-size: 18px;">💌 <strong>Message/Note:</strong> {res['note']}</p>
                </div>
            ''' for res in date_responses]) if date_responses else '<p style="font-size: 18px;">अजून तिने डेट Lock केलेली नाहीये! ⏳</p>'}
        </div>
    </div>
    """

if __name__ == '__main__':
    app.run(debug=True)