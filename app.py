from flask import Flask, render_template, request, redirect
from src.gerenciador import gerenciadorTarefas

app = Flask(__name__)

gerenciador = gerenciadorTarefas()

@app.route("/")
def index():
    tarefas = gerenciador.listartarefas()
    return render_template("index.html", tarefas=tarefas)

@app.route("/adicionar", methods=["POST"])
def adicionar():
    titulo = request.form.get("titulo")
    prioridade = request.form.get("prioridade", "Média")
    if titulo:
        gerenciador.adicionar_tarefa(titulo, prioridade)
    return redirect("/")

@app.route("/concluir/<int:tarefa_id>")
def concluir(tarefa_id):
    gerenciador.concluirTarefa(tarefa_id)
    return redirect("/")

@app.route("/remover/<int:tarefa_id>")
def remover(tarefa_id):
    gerenciador.remover_tarefa(tarefa_id)
    return redirect("/")

@app.route("/priorizar/<int:tarefa_id>")
def priorizar(tarefa_id):
    gerenciador.priorizarTarefa(tarefa_id)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
