class robot:
    """
    Robot Class. Contains attributes:
    :param name: Robot's class name
    :type name: str

    :param HP: Robot's Health Points
    :type HP: int

    :param attack: Robot's attack value
    :type attack: int

    :param defense: Robot's defense value
    :type name: int

    :param speed: Robot's speed value
    :type speed: int

    :param EP: Robot's Energy Points
    :type EP: int

    :param EP_req: Robot's required EP for a special move
    :type EP_req: int
    """
    def __init__(self,name,HP,attack,defense,speed,EP,EP_req):
        self.name=name
        self.HP=HP
        self.attack=attack
        self.defense=defense
        self.speed=speed
        self.EP=EP
        self.EP_req=EP_req

    def on_hit(self, damage):
        self.HP = self.HP - damage + self.defense

    def attack_bot(self):
        return self.attack

    def classic_attack_player(self):
        return self.attack