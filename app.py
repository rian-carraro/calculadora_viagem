from flask import Flask, render_template, request, flash

app = Flask(__name__)
app.secret_key = "segredo"


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        km_str = request.form.get("km", "").strip()
        km_l_str = request.form.get("km_l", "").strip()
        valor_str = request.form.get("valor", "").strip()

        erros = []

        if not km_str:
            erros.append("O valor da km é obrigatório.")
        if not km_l_str:
            erros.append("A quantidade de km_l é obrigatória.")
        if not valor_str:
            erros.append("O percentual de valor é obrigatório.")

        km = None
        km_l = None
        valor = None

        if km_str:
            try:
                km = float(km_str)
                if km <= 0:
                    erros.append("O valor da km deve ser maior que zero.")
            except ValueError:
                erros.append("O valor da km deve ser numérico.")

        if km_l_str:
            try:
                km_l = int(km_l_str)
                if km_l <= 0:
                    erros.append("A quantidade de km_l deve ser maior que zero.")
            except ValueError:
                erros.append("A quantidade de km_l deve ser um número inteiro.")

        if valor_str:
            try:
                valor = float(valor_str)
                if valor < 0:
                    erros.append("O percentual de valor deve ser maior ou igual a zero.")
            except ValueError:
                erros.append("entre em contato.")

        if erros:
            for erro in erros:
                flash(erro)
            return render_template("index.html")

        litros_necessario = round ( km / km_l)
        custo_total = round ( litros_necessario * valor ,2)
        custo_km = round ( custo_total / km ,2)

        if km_l <= 8:
            classificacao = "Beberão"
            cor = "danger"
        elif km_l <= 15:
            classificacao = "Padrão"
            cor = "warning"      
        elif km_l <= 18:
            classificacao = "Econômico"
            cor = "success"
        elif km_l > 18:
            classificacao = "Super Econômico"
            cor = "success"
        else :
            classificacao = "seu carro é pika"
            cor = "roxo"

        return render_template(
            "resultado.html",
            litros_necessario=litros_necessario,
            custo_total=custo_total,
            custo_km=custo_km,
            classificacao=classificacao,
            cor=cor
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)