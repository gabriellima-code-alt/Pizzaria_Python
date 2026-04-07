class Pizza:
    def __init__(self, id, sabores, tamanho, massa):
        self.id = id
        self.sabores = sabores  # Lista de sabores (ex: ['Calabresa', 'Queijo'])
        self.tamanho = tamanho  # P, M, G, GG
        self.massa = massa      # Tradicional, Fina, Integral, etc.
    
    def to_dict(self):
        return {
            "id": self.id,
            "sabores": self.sabores,
            "tamanho": self.tamanho,
            "massa": self.massa
        }
    
    @staticmethod
    def from_dict(dado):
        return Pizza(
            dado["id"],
            dado["sabores"],
            dado["tamanho"],
            dado["massa"]
        )