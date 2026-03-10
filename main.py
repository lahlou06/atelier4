class employee:
    def __init__(self, NumPermis,nom,prenom):
        self.NumPermis=NumPermis
        self.nom=nom
        self.prenom=prenom
        self.voiteureService=None
    def affecter_voiture(selfself,voiture):
        if self.voitureService==None:
            if voiture.chauffeur==None:
                self.voitureService=voiture
                voiture.chauffeur=self
        else:
            print("la voiture contienne déja un chauffeur")
        else:
            print("le chauffeur a déja une voiture de service")
    def retirer_voiture(self):
        if self.voitureService=None
           self.voitureService.chauffeur=None
           self.voitureService=None
        else:
           print("la voiture est déja libre")
    def afficherInformation(self):
           print(f"l'employee {self.nom} {self.prenom} qui contient numéro de permis"{self.NumPermis}")
           if self.voitureService=None:
           print (f"le chauffeur possede la voiture : {self.voitureService.matricule}")
        else:
           print("il n'a pas de voiture pour l'instant")
           

