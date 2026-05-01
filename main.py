from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    # Variables para botones
    button_python = False
    button_html = False
    button_discord = False
    button_db = False

    # Variables del formulario
    email = ""
    text = ""

    if request.method == 'POST':
        # Detectar qué botón se presionó
        if 'button_python' in request.form:
            button_python = True
        if 'button_html' in request.form:
            button_html = True
        if 'button_discord' in request.form:
            button_discord = True
        if 'button_db' in request.form:
            button_db = True

        # Guardar datos del formulario
        email = request.form.get('email')
        text = request.form.get('text')

        # (opcional para probar)
        print("Email:", email)
        print("Mensaje:", text)

    return render_template(
        'index.html',
        button_python=button_python,
        button_html=button_html,
        button_discord=button_discord,
        button_db=button_db,
        email=email,
        text=text
    )

if __name__ == "__main__":
    app.run(debug=True)