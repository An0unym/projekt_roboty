class Robot:
    """
    Robot Class. Contains attributes:
    :param name: Robot's class name
    :type name: str

    :param hp: Robot's Health Points
    :type hp: int

    :param attack: Robot's attack value
    :type attack: int

    :param defense: Robot's defense value
    :type name: int

    :param speed: Robot's speed value
    :type speed: int

    :param ep: Robot's Energy Points
    :type ep: int

    :param ep_req: Robot's required ep for a special move
    :type ep_req: int
    
    :param active: check for active abilities
    :type active: int
    """
    def __init__(self,name,hp,attack,defense,speed,ep_req,ep = 0,active = 0):
        self.name=name
        self.hp=hp
        self.attack=attack
        self.defense=defense
        self.speed=speed
        self.ep=ep
        self.ep_req=ep_req
        self.active=active

    def special_move(self,defense):
        match self.name:
            case "fighter":
                return self.attack+defense
            case "heavy":
                self.active = 2
                self.defense = self.defense*2
                return defense


    def on_hit(self, damage):
        self.hp = self.hp - damage + self.defense

    def attack_bot(self):
        return self.attack

    def classic_attack_player(self):
        return self.attack