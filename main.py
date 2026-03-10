from encodings.punycode import selective_find


class employe:
    def __init__(self, NumPermis,nom,prenom):
        self.NumPermis=NumPermis
        self.nom=nom
        self.prenom=prenom
        self.voiteureService=None
def afficherInformations(self):
    print("Employe")
    print("Numero permis :", self.numeroPermis)
    print("Nom :", self.nom)
    print("Prenom :", self.prenom)

    if self.voitureService is not None:
        print("Voiture service :", self.voitureService.matricule)
    else:
        print("Aucune voiture service")
def affecterVoiture(self,voiture):
      if self.voitureService!=None:
             print("Erreur:employe a deja une voiture")
             return
      if voiture.chauffeur!=None:
             print("Erreur:voiture deja affectee")
             return
      self.voitureService=voiture
      voiture.chauffeur=selective_find(  print("Voiture affectee avec succes"))
def retirerVoiture(self):
    if self.voitureService==None:
        print("Aucune voiture a retirer")
        return
    voiture=self.voitureService
    self.voitureService=None
    voiture.chauffeur=None
    print("Voiture retiree avec succes")
class Voiture:
    def __init__(self,matricule,annee,marque,kilometrage):
        self.matricule=matricule
        self.annee=annee
        self.marque=marque
        self.kilometrage=kilometrage
        self.chauffeur=None
def afficherInformations(self):
    print("Voiture")
    print("Matricule:",self.matricule)
    print("Annee:",self.annee)
    print("Marque:",self.marque)
    print("Kilometrage:",self.kilometrage)
    if self.chauffeur!=None:
        print("Chauffeur:",self.chauffeur.nom,self.chauffeur.prenom)
    else:
        print("Aucun chauffeur")
e1=employe("P001","Benali","Karim")
e2=employe("P002","Lahlou","Lachi")
e3=employe("P003","Dubois","Sarah")

v1=Voiture("AAA111",2020,"Toyota",40000)
v2=Voiture("BBB222",2021,"Honda",30000)
v3=Voiture("CCC333",2022,"Ford",20000)
print("Debut")
e1.afficherInformations()
e2.afficherInformations()
e3.afficherInformations()

v1.afficherInformations()
v2.afficherInformations()
v3.afficherInformations()
print("Affectation voitures")

e1.affecterVoiture(v1)
e2.affecterVoiture(v2)

print("Informations apres affectation")

e1.afficherInformations()
e2.afficherInformations()

v1.afficherInformations()
v2.afficherInformations()
print("Retirer voiture")

e1.retirerVoiture()

e1.afficherInformations()
v1.afficherInformations()

print("Test erreur voiture deja affectee")

e3.affecterVoiture(v2)



