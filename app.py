import nltk
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('omw-1.4')

from flask import Flask, render_template, request, jsonify
import text2emotion as te
import random

# Descarga recursos adicionales si faltan
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
    nltk.download('punkt')

app = Flask(__name__)

# Base de canciones por emoción (ahora con canciones en español)
recomendaciones = {
    "Happy": [
        "Happy – Pharrell", "Good Life – OneRepublic", "Walking on Sunshine – Katrina & The Waves",
        "Can't Stop the Feeling – Justin Timberlake", "Uptown Funk – Bruno Mars",
        "Vivir Mi Vida – Marc Anthony", "La Vida es un Carnaval – Celia Cruz",
        "Eres Tú – Mocedades", "Color Esperanza – Diego Torres", "Bailando – Enrique Iglesias"
    ],
    "Angry": [
        "Numb – Linkin Park", "Killing in the Name – Rage Against The Machine", "Break Stuff – Limp Bizkit",
        "Duality – Slipknot", "Given Up – Linkin Park",
        "Me Cago en Todo – Def Con Dos", "Puto – Molotov",
        "La Ley de Murphy – Ska-P", "El Baile de los Que Sobran – Los Prisioneros"
    ],
    "Surprise": [
        "Bohemian Rhapsody – Queen", "Take on Me – a-ha", "Thriller – Michael Jackson",
        "I Gotta Feeling – Black Eyed Peas", "Don't Stop Me Now – Queen",
        "De Música Ligera – Soda Stereo", "Rayando el Sol – Maná",
        "Matador – Los Fabulosos Cadillacs", "Llamado de Emergencia – Daddy Yankee"
    ],
    "Sad": [
        "Fix You – Coldplay", "Someone Like You – Adele", "The Night We Met – Lord Huron",
        "Tears in Heaven – Eric Clapton", "Skinny Love – Bon Iver",
        "La Flaca – Jarabe de Palo", "Si Tú No Estás Aquí – Rosana",
        "Por Amarte Así – Cristian Castro", "El Sol No Regresa – La Quinta Estación",
        "Hasta la Raíz – Natalia Lafourcade"
    ],
    "Fear": [
        "Creep – Radiohead", "Everybody Hurts – R.E.M.", "The Sound of Silence – Simon & Garfunkel",
        "Disturbia – Rihanna", "Boulevard of Broken Dreams – Green Day",
        "La Llorona – Chavela Vargas", "Ojos Españoles – Mecano",
        "Mariposa Traicionera – Maná", "Lobo Hombre en París – La Unión"
    ]
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analizar', methods=['POST'])
def analizar():
    texto = request.form.get('texto', '')
    if not texto:
        return jsonify({'error': 'Texto vacío'})

    emociones = te.get_emotion(texto)
    emocion_principal = max(emociones, key=emociones.get)

    canciones = recomendaciones.get(emocion_principal, [])

    # Selecciona 3 canciones aleatorias para que varíe
    if len(canciones) > 3:
        canciones = random.sample(canciones, 3)

    return jsonify({
        'emocion': emocion_principal,
        'emociones': emociones,
        'canciones': canciones
    })

if __name__ == '__main__':
    app.run(debug=True)
