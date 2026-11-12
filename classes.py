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

    def __init__(self,name):
        match str(name):
            case "fighter":
                self.name = name
                self.hp = 80
                self.attack = 20
                self.defense = 2
                self.speed = 6
                self.ep = 0
                self.ep_req = 2
                self.active = 0
            case "heavy":
                self.name = name
                self.hp = 120
                self.attack = 10
                self.defense = 5
                self.speed = 1
                self.ep = 0
                self.ep_req = 4
                self.active = 0
            case "sleeper":
                self.name = name
                self.hp = 85
                self.attack = 15
                self.defense = 3
                self.speed = 4
                self.ep = 0
                self.ep_req = 3
                self.active = 0
            case "warlock":
                self.name = name
                self.hp = 70
                self.attack = 5
                self.defense = 5
                self.speed = 5
                self.ep = 0
                self.ep_req = 2
                self.active = 0
            case "stump":
                self.name = name
                self.hp = 60
                self.attack = 7
                self.defense = 2
                self.speed = 2
                self.ep = 0
                self.ep_req = 1
                self.active = 0
            case "barbarian":
                self.name = name
                self.hp = 80
                self.attack = 15
                self.defense = 4
                self.speed = 3
                self.ep = 0
                self.ep_req = 3
                self.active = 0

    def special_move(self,defense,attack):
        match str(self.name):
            case "fighter":
                self.ep = 0
                return self.attack+defense
            case "heavy":
                self.active = 2
                self.ep = 0
                self.defense = self.defense*2
                return defense
            case "sleeper":
                self.active = 3
                self.ep = 0
                self.speed = self.speed*2
                return defense
            case "warlock":
                self.ep = 0
                self.attack = self.attack*2
                return defense
            case "stump":
                self.ep = 0
                self.defense = (self.defense+1)%attack
                return defense
            case "barbarian":
                self.ep = 0
                self.active = 2
                self.attack = self.attack * 2
                return defense


    def on_hit(self, damage):
        self.hp = self.hp - damage + self.defense

    def attack_bot(self):
        return self.attack

    def classic_attack_player(self):
        return self.attack

    def active_handling(self):
        if self.active > 0:
            self.active -=1
        if self.active == 0:
            match str(self.name):
                case "heavy":
                    self.defense = int(self.defense/2)
                case "sleeper":
                    self.speed = int(self.speed/2)
                case "barbarian":
                    self.attack = int(round(self.attack/2))
            self.active = -1