from flask import Flask, render_template, redirect, request

app = Flask(__name__)

@app.get("/") 

def index(): 
  return redirect("/hello")

@app.route("/hello")
def hello():
    page_name = "Home"
    name = request.args.get("name", "world")
    message = f"Olá, {name} !!"
    return render_template("hello.html", page_name=page_name, message=message)

@app.route("/list")
def list():
    itens = ["Felipe", "Gabriel", "Pedro"]
    return render_template("list.html", itens=itens, page_name="Visitantes")