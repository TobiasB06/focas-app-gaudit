class Seal:
    def __init__(self, id=None, name="", seal_type="", location="", diet="", description="", fun_facts="", image_url="", distribution_map_url=""):
        self.id = id
        self.name = name
        self.seal_type = seal_type
        self.location = location
        self.diet = diet
        self.description = description
        self.fun_facts = fun_facts
        self.image_url = image_url
        self.distribution_map_url = distribution_map_url

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "seal_type": self.seal_type,
            "location": self.location,
            "diet": self.diet,
            "description": self.description,
            "fun_facts": self.fun_facts,
            "image_url": self.image_url,
            "distribution_map_url": self.distribution_map_url,
        }
