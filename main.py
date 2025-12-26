from cofg import *

a=Article('','',1,1)

def quantity():
    try :
        quant=int(input("Quantiter de l'article: "))
        if quant<=0:
            print("Quantiter invalide \n Veillez ressaiyer")
            return quantity()
        return quant
    except ValueError:
        print("Quantiter invalide \n Veillez ressaiye a nouveaux")
        return quantity()
def mo():
    while True :
        print("1 Dimunier la quantiter d'un article: ")
        print("2 Augementer la quantiter d'un article: ")
        print("3 Quitter")
        try :
            qu=int(input("Option a effectuer: "))
            if qu==1:
                a.decrease_quantity_article()
            elif qu==2:
                a.increment_quantity_article()
            elif qu==3:
                break  
            else:
                print("Imposible d'effectuer cette Option")
                
        except ValueError:
            print("ERROR :Imposible d'effectuer cette Option")


def menu_modification():
    while True :
        print("--------Parametre d'articles--------")
        print("1 Modifier la categorie d'un article: ")
        print("2 Modifier le nom d'un article: ")
        print("3 Modifier le prix d'un article: ")
        print("4 Augementer&Dimunier la quantiter d'un article: ")
        print("5 Quitter")
        try:
            op=int(input("Option a effectuer: "))
            if op==1:
                a.modifier_categorie()
            elif op==2:
                a.modifier_name()
            elif op==3:
                a.modifier_price()
            elif op==4:
                mo()
            elif op==5:
                break  
            else :
                print("Imposible d'effectuer cette Option")
                return menu_modification()
        except ValueError:
            print("OPTION INVALIDE")
        
def Menu_main():
    print("---------------Menu-----------------")
    print("1 Ajouter un article ")
    print("2 Acheter un article ")
    print("3 Modifier un article ")
    print("4 Supprimer  un article ")
    print("5 Rechercher un article ")
    print("6 Afficher tous les article ")
    print("7 Historique")
    print("8 Quitter ")



while True:
    alert_and_avert()
    Menu_main()
    try :
        option=int(input("Option a effectue: "))
        if option==1:
            categorie=str(input("Categorie de l'article: "))
            nom=str(input("Nom de l'article: "))
            prix=float(input("Prix de l'article: "))
            quantiter=int(input("Quantiter de l'article: "))
            a=Article(categorie,nom,prix,quantiter)
            a.ajouter_un_article()
            
        elif option==2:
            
            a.retirer_un_article()
        elif option==3:
            menu_modification()
        elif option==4:
            a.delete()
        elif option==5:
            a.search()
        elif option==6:
            a.afficher_liste()
        elif option==7:
            a.historique()
        elif option==8:
            
            break
        else:
            print("Option imposible veillez ")       
    except ValueError:
        print("OPTION INVALIDE")
    except sqlite3.IntegrityError:
        print(f"\n Ce nom existe deja")