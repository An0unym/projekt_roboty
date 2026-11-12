from classes import Robot

available_classes = ["fighter","heavy"]

def create_character():
    name = str(input())
    if name not in available_classes:
        print("invalid class - assigning fighter")
        return Robot("fighter")
    character = Robot(name)
    return character

player = create_character()
bot = create_character()

def game_loop():
    while player.hp > 0 or bot.hp > 0:
        if player.speed > bot.speed:
            bot.on_hit(player.attack)
            if bot.ep==bot.ep_req:
                player.on_hit(bot.special_move(player.defense))
            else:
                player.on_hit(bot.attack)
        else:
            player.on_hit(player.defense)
            bot.on_hit(player.attack)
        print(f"player: {player.hp}   bot: {bot.hp}")

game_loop()