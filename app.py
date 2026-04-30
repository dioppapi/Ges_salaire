from flask import Flask,request,render_template,redirect,url_for,session
from werkzeug.security import check_password_hash
from dotenv import load_dotenv
load_dotenv()
import os
import mysql.connector
app=Flask(__name__)
app.secret_key=os.getenv("db_secret_key")
def connetion():
    return mysql.connector.connect(
        host=os.getenv("db_host"),
        user=os.getenv("db_user"),
        password=os.getenv("db_password"),
        database=os.getenv("db_name"))
@app.route('/')
def index():
    if 'nom' not in session:
        return redirect(url_for('login'))
    return render_template("index.html")
@app.route('/ajouter',methods=['GET', 'POST'])
def ajouter():
    if 'nom' not in session:
        return redirect(url_for('login'))
    if request.method=="POST":
        nom=request.form.get('nom')
        prenom=request.form.get('prenom') 
        cnss=float(request.form.get('cnss'))
        cnam=float(request.form.get('cnam'))
        grade=request.form.get('grade')
        if grade=="cadre":
            salaire=42500
            net=int(salaire-((salaire*cnss)+(salaire*cnam)))
        elif grade=="agent":
            salaire=32000
            net=int(salaire-((salaire*cnss)+(salaire*cnam)))
        else:
            salaire=15000
            net=int(salaire-((salaire*cnss)+(salaire*cnam)))
        conn=connetion()
        with conn.cursor() as curs:
            curs.execute("insert into employe (nom,prenom,grade,cnss,cnam,salaire,net) values(%s,%s,%s,%s,%s,%s,%s)",(nom,prenom,grade,cnss,cnam,salaire,net))
            conn.commit()
        conn.close()
        return redirect(url_for('liste'))
    return render_template("femployer.html")
@app.route('/liste_des_employe')
def liste():
    if 'nom' not in session:
        return redirect(url_for('login'))
    conn=connetion()
    curs=conn.cursor(dictionary=True)
    curs.execute(" select * from employe ")
    li=curs.fetchall()
    conn.close()
    return render_template("liste.html",li=li)
@app.route('/modifier/<int:employe_id>', methods=['GET', 'POST'])
def modifier(employe_id):
    if 'nom' not in session:
        return redirect(url_for('login'))
    conn=connetion()
    with conn.cursor(dictionary=True) as curs:
        curs.execute(" select * from employe where id=%s",(employe_id,))
        employe=curs.fetchone()
        
    if request.method=='POST':
        nom=request.form.get('nom') or employe['nom']
        prenom=request.form.get('prenom')or employe['prenom']
        cnss=float(request.form.get('cnss'))
        cnam=float(request.form.get('cnam'))
        grade=request.form.get('grade') or employe['grade']
        if grade=="cadre":
            salaire=42500
            net=int(salaire-((salaire*cnss)+(salaire*cnam)))
        elif grade=="agent":
            salaire=32000
            net=int(salaire-((salaire*cnss)+(salaire*cnam)))
        else:
            salaire=15000
            net=int(salaire-((salaire*cnss)+(salaire*cnam)))
        conn=connetion()
        with conn.cursor() as curs:
            curs.execute("update employe set nom=%s,prenom=%s,grade=%s,cnss=%s,cnam=%s,salaire=%s,net=%s where id=%s",(nom,prenom,grade,cnss,cnam,salaire,net,employe_id))
            conn.commit()
        conn.close()
        return redirect(url_for('liste'))
    conn.close()
    return render_template("modifier.html", employe=employe)
@app.route('/supprimer/<int:employe_id>')
def supprimer(employe_id):
    if 'nom' not in session:
        return redirect(url_for('login'))
    conn=connetion()
    with conn.cursor(dictionary=True) as curs:
        curs.execute("delete from employe where id=%s",(employe_id,))
        conn.commit()
    conn.close()
    return redirect(url_for('liste'))
@app.route('/login', methods=['GET','POST'])
def login():
    erreur=""
    if request.method=="POST":
        nom=request.form.get('nom')
        mdp=request.form.get('mdp')
         
        conn=connetion()
        with conn.cursor(dictionary=True) as curs:
            curs.execute("select * from user where nom=%s",(nom,))
            user=curs.fetchone()
            conn.close()
        
        if user and check_password_hash(user['mdp'],mdp):
            session['nom']=user['nom']
            return redirect(url_for("index"))
        else:
            erreur="Mot de passe incorrect"
    return render_template("login.html",erreur=erreur)
@app.route('/logout',methods=['GET','POST'])
def logout():
    session.clear()
    return redirect(url_for('login'))
if __name__=='__main__':
    app.run(debug=True,port=3500)
