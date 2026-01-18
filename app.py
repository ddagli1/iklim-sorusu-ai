from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Önceden tanımlanmış iklim soruları ve cevapları
iklim_verisi = {
    "küresel ısınma nedir?": "Küresel ısınma, atmosferdeki sera gazlarının artmasıyla dünya sıcaklığının yükselmesidir.",
    "iklim değişikliği neden olur?": "Fosil yakıt kullanımı, ormansızlaşma ve sanayi faaliyetleri ana nedenlerdir.",
    "sera etkisi nedir?": "Güneş ışınlarının atmosferdeki gazlar tarafından tutularak dünyanın ısınmasıdır.",
    "karbon ayak izi nasıl azaltılır?": "Enerji tasarrufu yaparak, geri dönüşüme önem vererek ve toplu taşıma kullanarak azaltılabilir."
}

@app.route('/')
def ana_sayfa():
    return render_template('index.html')

@app.route('/soru-sor', methods=['POST'])
def cevap_ver():
    kullanici_sorusu = request.json.get("soru", "").lower().strip()
    
    # Soruyu sözlükte ara, yoksa varsayılan cevabı dön
    cevap = iklim_verisi.get(kullanici_sorusu, "Maalesef bu konu hakkında henüz bilgi sahibi değilim.")
    
    return jsonify({"cevap": cevap})

if __name__ == '__main__':
    app.run(debug=True)