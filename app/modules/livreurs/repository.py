from app.modules.livreurs.models import Livreur

class LivreurRepository:
    def __init__(self, db):
        self.db = db

    def create(self, livreur_data):
        self.db.add(livreur_data)
        self.db.commit()
        self.db.refresh(livreur_data)
        return livreur_data

    def get_all(self):
        return self.db.query(Livreur).all()

    def get(self, livreur_id):
        return self.db.query(Livreur).filter(Livreur.id == livreur_id).first()

    def update(self, livreur_id, livreur_data):
        livreur = self.get(livreur_id)
        if not livreur:
            return None
        for key, value in livreur_data.items():
            setattr(livreur, key, value)
        self.db.commit()
        self.db.refresh(livreur)
        return livreur

    def delete(self, livreur_id):
        livreur = self.get(livreur_id)
        if not livreur:
            return None
        self.db.delete(livreur)
        self.db.commit()
        return livreur
