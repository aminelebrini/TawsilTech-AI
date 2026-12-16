from app.modules.livreurs.repository import LivreurRepository


class LivreurService:
    def __init__(self, livreur_repository):
        self.livreur_repository = livreur_repository

    def create_livreur(self, livreur_data):
        return self.livreur_repository.create(livreur_data)

    def get_all_livreurs(self):
        return self.livreur_repository.get_all()

    def get_livreur_by_id(self, livreur_id: int):
        return self.livreur_repository.get(livreur_id)

    def update_livreur(self, livreur_id, livreur_data):
        return self.livreur_repository.update(livreur_id, livreur_data)

    def delete_livreur(self, livreur_id):
        return self.livreur_repository.delete(livreur_id)