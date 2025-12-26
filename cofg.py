import sqlite3
import datetime
#----Base de Donnes-----
conn=sqlite3.connect('data/data.db')
cursor=conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS articles (
        id INTEGER PRIMARY KEY,
        categorie TEXT,
        name TEXT UNIQUE,
        price INTEGER,
        quantity INTEGER
    )
    
''')

#variable globale
names=[]
cursor.execute("SELECT name FROM articles")
for name in cursor.fetchall():
    names.append(name[0])
conn.commit()
#fonction independant
def recherche():
    try:
        article=input("Entrer le nom de l'article: ")
        if article.capitalize() not in names:
            print(name)
            print(f"Aucun article de ce nom '{article}' veillez reesaiyer")
            return recherche()
        
        return article.capitalize()
    except ValueError:
        print("Nom invalide \n veillez entrer un nom valide")
        return recherche()



#Configuration de chaque article
def alert_and_avert():
    cursor.execute("SELECT * FROM articles")
    for art in cursor.fetchall():
        if art[4]==0:
            print("       🚫️🚫️ ALERTE ️🚫️🚫       ")
            print(f"🚫️ {art[2]} en rupture de stockes 🚫️")
            print(f"🚫️ {art[2]} en rupture de stockes 🚫️")
        elif art[4]<=10:
            print("      🛑️Avertissement🛑      ️")
            print(f"{art[2]} en rupture de stockes️️")
    conn.commit()
    

class Article():
    def __init__(self,categorie,name,price,quantity):
        self.categorie=categorie.capitalize()
        self.name=name.capitalize()
        self.price=price
        self.quantity=quantity
#Ajouter un article a la base de donnee        
    def ajouter_un_article(self):
        
            cursor.execute("INSERT INTO articles (categorie,name,price,quantity) VALUES (?,?,?,?)",(self.categorie,self.name,self.price,self.quantity))
            with open(f"Historiques/historique{datetime.datetime.now().date()}.txt","a") as h:
                h.write("----------------Article ajouter-------------\n")
                h.write(f"Categorie:{self.categorie} Nom:{self.name} Prix:{self.price} Quantiter:{self.quantity}\n")
                h.write("--------------------------------------------------\n")
            conn.commit()
            print("📥️ Article ajouter avec succes")
        
            return 
    #Diminuer la quantiter de l'article payer    
    def retirer_un_article(self):
        article=recherche()
        cursor.execute("SELECT * FROM articles")
        for art in cursor.fetchall():
            if article==art[2]:
                if art[4]>=1:
                    cursor.execute("DELETE FROM articles WHERE id=?",(art[0],))
                    cursor.execute("INSERT INTO articles (categorie,name,price,quantity) VALUES (?,?,?,?)",(art[1],article,art[3],art[4]-1))
                    conn.commit()
                    
                else :
                    print("Quantiter insufissante veillez ajouter plus de quantiter")
                    return self.increment_quantity_article()
#Modification d'un article     
    
    def modifier_categorie(self):
        article=recherche()
        cursor.execute("SELECT * FROM articles")
        for art in cursor.fetchall():
                if article==art[2]:
                    print(art[0])
                    new_categorie=str(input(f"Entre la nouvelle categorie de l'article {article} : "))
                    cursor.execute("DELETE FROM articles WHERE id=?",(art[0],))
                    cursor.execute("INSERT INTO articles (categorie,name,price,quantity) VALUES (?,?,?,?)",(new_categorie.capitalize(),art[2],art[3],art[4]))
                    with open(f"Historiques/historique{datetime.datetime.now().date()}.txt","a") as h:
                        h.write(f"Modification de la Categorie {art[1]} de l'{art[2]} en {new_categorie} \n")
                        h.write(f"Categorie:{new_categorie} Nom:{art[2]} Prix:{art[3]} Quantiter:{art[4]}\n")
                        h.write("--------------------------------------------------\n")
                    conn.commit()
                    print("📝️ Modification effectuer avec succes")

    def modifier_name(self):
            article=recherche()
            cursor.execute("SELECT * FROM articles")
            for art in cursor.fetchall():
                if article==art[2]:
                    print(art[0])
                    new_name=str(input(f"Entre le nouveaux nom de l'article {article} : "))
                    cursor.execute("DELETE FROM articles WHERE id=?",(art[0],))
                    cursor.execute("INSERT INTO articles (categorie,name,price,quantity) VALUES (?,?,?,?)",(art[1],new_name.capitalize(),art[3],art[4]))
                    with open(f"Historiques/historique{datetime.datetime.now().date()}.txt","a") as h:
                        h.write(f"--------Modification du Nom {art[2]} en {new_name}------- \n")
                        h.write(f"Categorie:{art[1]} Nom:{new_name} Prix:{art[3]} Quantiter:{art[4]}\n")
                        h.write("--------------------------------------------------\n")
                    conn.commit()
                    print("📝️ Modification effectuer avec succes")
    def modifier_price(self):
            cursor.execute("SELECT * FROM articles")
            article=recherche()
            for art in cursor.fetchall():
                if article==art[2]:
                    print(art[0])
                    price=float(input(f"Entre le nouveaux prix de l'article {article} : "))
                    
                    cursor.execute("DELETE FROM articles WHERE id=?",(art[0],))
                    cursor.execute("INSERT INTO articles (categorie,name,price,quantity) VALUES (?,?,?,?)",(art[1],art[2],price,art[4]))
                    with open(f"Historiques/historique{datetime.datetime.now().date()}.txt","a") as h:
                        h.write(f"Modification du Prix {art[3]} de l'{art[2]} en {price} \n")
                        h.write(f"Categorie:{art[1]} Nom:{art[2]} Prix:{price} Quantiter:{art[4]}\n")
                        h.write("--------------------------------------------------\n")
                    conn.commit()
                    print("📝️ Modification effectuer avec succes")

#Augmenter la quantiter d'un article specifique           
    def increment_quantity_article(self):
        article=recherche()
        cursor.execute("SELECT * FROM articles")
        for art in cursor.fetchall():
            if article==art[2]:
                try :
                    quant=int(input(f"Entrer la quantite de l'aticle {article} a augmenter :"))
                    if quant<=1:
                        cursor.execute("DELETE FROM articles WHERE id=?",(art[0],))
                        cursor.execute("INSERT INTO articles (categorie,name,price,quantity) VALUES (?,?,?,?)",(art[1],article,art[3],art[4]+quant))
                        with open(f"Historiques/historique{datetime.datetime.now().date()}.txt","a") as h:
                            h.write(f"-------Augmentation {quant} du quantiter de l'{art[2]}------\n")
                            h.write(f"Categorie:{art[1]} Nom:{art[2]} Prix:{art[3]} Quantiter:{art[4]+quant}\n")
                            h.write("--------------------------------------------------\n")
                        conn.commit()
                        print("📝️ Modification effectuer avec succes")
                    else :
                        return self.increment_quantity_article()
                except ValueError:
                    print("Quantiter invalide ")
                    self.increment_quantity_article()
#Diminution importante de la quantity d'un article    
    def decrease_quantity_article(self):
        article=recherche()
        cursor.execute("SELECT * FROM articles")
        for art in cursor.fetchall():
            if article==art[2]:
                try :
                    quant=int(input(f"Entrer la quantite de l'aticle {article} a dinumier :"))
                    if art[4]-quant>=0:
                        cursor.execute("DELETE FROM articles WHERE id=?",(art[0],))
                        cursor.execute("INSERT INTO articles (categorie,name,price,quantity) VALUES (?,?,?,?)",(art[1],article,art[3],art[4]-quant))
                        conn.commit()
                        print("📝️ Modification effectuer avec succes")
                        with open(f"Historiques/historique{datetime.datetime.now().date()}.txt","a") as h:
                            h.write(f"--------Dimunition {quant} de quantiter de l'article {art[2]}------\n")
                            h.write(f"Categorie:{art[1]} Nom:{art[2]} Prix:{art[3]} Quantiter:{art[4] - quant}\n")
                            h.write("--------------------------------------------------\n")
                    else:
                        print(f"Vous ne pouver pas dinumier plus que la quantiter actuelle {art[4]}")
                        return self.decrease_quantity_article()
                except ValueError:
                    print("Quantiter invalide ")
                    self.decrease_quantity_article()
#Supprimer un article    
    def delete(self):
        article = recherche()
        cursor.execute("SELECT * FROM articles")
        for art in cursor.fetchall():
            if article==art[2]:
                print(art[0])
                cursor.execute("DELETE FROM articles WHERE id=?",(art[0],))
        conn.commit()
        
        return print("🗑️ Suppression de l'article reussir")
#Information sur  un article     
    def search(self):
        article = recherche()
        cursor.execute("SELECT * FROM articles")
        for art in cursor.fetchall():
            if article==art[2]:
                print("| Categorie |    | Nom |    | Prix |    | Quantiter |")
                print(f"|  {art[1]}  |    |  {art[2]}  |    |  {art[3]}  |    |  {art[4]}  |")
        conn.commit()
        
#Afficher tous les article actuelle        
    def afficher_liste(self):
        cursor.execute("SELECT * FROM articles")
        i=1
        for art in cursor.fetchall():
            print(f'{i}: {art[1]}  {art[2]}  {art[3]}  {art[4]}')
            i+=1
        conn.commit()   
    def historique(self):
        try :
            with open(f"Historiques/historique{datetime.datetime.now().date()}.txt","r") as h:
                his=h.read()
                print(his)
        except FileNotFoundError:
            print("L'historique est vide ")
#a=Article('m','n',78,89)
#a.afficher_liste()
    