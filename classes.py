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


class Fighter(Robot):
    def __init__(self):
        super().__init__("fighter", hp=80, attack=20, defense=2, speed=6, ep_req=2)

    def special_move(self, target):
        self.ep = 0
        return self.attack + target.defense


class Heavy(Robot):
    def __init__(self):
        super().__init__("heavy", hp=120, attack=10, defense=5, speed=1, ep_req=4)

    def special_move(self, target):
        self.active = 2
        self.ep = 0
        self.defense = self.defense * 2
        return target.defense

    def end_effect(self):
        self.defense = int(self.defense / 2)


class Sleeper(Robot):
    def __init__(self):
        super().__init__("sleeper", hp=85, attack=15, defense=3, speed=4, ep_req=3)

    def special_move(self, target):
        self.active = 3
        self.ep = 0
        self.speed = self.speed * 2
        return target.defense

    def end_effect(self):
        self.speed = int(self.speed / 2)


class Warlock(Robot):
    def __init__(self):
        super().__init__("warlock", hp=70, attack=5, defense=5, speed=5, ep_req=2)

    def special_move(self, target):
        self.ep = 0
        self.attack = self.attack * 2
        return target.defense


class Stump(Robot):
    def __init__(self):
        super().__init__("stump", hp=60, attack=7, defense=2, speed=2, ep_req=1)

    def special_move(self, target):
        self.ep = 0
        self.defense = (self.defense + 1) % target.attack
        return target.defense


class Barbarian(Robot):
    def __init__(self):
        super().__init__("barbarian", hp=80, attack=15, defense=4, speed=3, ep_req=3)

    def special_move(self, target):
        self.ep = 0
        self.active = 2
        self.attack = self.attack * 2
        return target.defense

    def end_effect(self):
        self.attack = int(round(self.attack / 2))


ROBOT_CLASSES = {
    "fighter": Fighter,
    "heavy": Heavy,
    "sleeper": Sleeper,
    "warlock": Warlock,
    "barbarian": Barbarian,
    "stump": Stump,
}
