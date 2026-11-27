class Robot:
    """
    Base class for all the robots. attributes:
    :param name: Class name (str)
    :param hp: Health Points (int)
    :param attack: Attack strength (int)
    :param defense: Defense value (int)
    :param speed: Speed value determines which robot starts first (int)
    :param ep: Current energy for a special ability (int)
    :param ep_req: Energy required to use a special ability (int)
    :param active: Active effect timer (int)
    """

    def __init__(self, name, hp, attack, defense, speed, ep_req):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.defense = defense
        self.speed = speed
        self.ep = 0
        self.ep_req = ep_req
        self.active = -1

    # ---------- dunder methods ----------

    def __str__(self):
        # robot stats
        return f"{self.name} (HP: {self.hp}; EP {self.ep}/{self.ep_req})"

    def __bool__(self):
        # check whether the robot is alive
        return self.hp > 0

    def __lt__(self, other):
        # speed check
        return self.speed < other.speed

    # ---------- common behaviour ----------

    def can_use_special(self):
        return self.ep >= self.ep_req

    def on_hit(self, damage):
        self.hp = self.hp - damage + self.defense

    def special_move(self, target):
        raise NotImplementedError

    def end_effect(self):
        pass

    def active_handling(self):
        if self.active > 0:
            self.active -= 1
        if self.active == 0:
            self.end_effect()
            self.active = -1