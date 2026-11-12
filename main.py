from classes import Robot

available_classes = ["fighter","heavy","sleeper","warlock","barbarian","stump"]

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
    while player.hp > 0 and bot.hp > 0:
        if player.speed > bot.speed:
            if player.ep == player.ep_req:
                bot.on_hit(player.special_move(bot.defense,bot.attack))
            else:
                bot.on_hit(player.attack)
            if bot.ep==bot.ep_req:
                player.on_hit(bot.special_move(player.defense,player.attack))
            else:
                player.on_hit(bot.attack)
        else:
            if bot.ep == bot.ep_req:
                player.on_hit(bot.special_move(player.defense,player.attack))
            else:
                player.on_hit(bot.attack)
            if player.ep == player.ep_req:
                bot.on_hit(player.special_move(bot.defense,bot.attack))
            else:
                bot.on_hit(player.attack)
        print(f"player: {player.hp}   bot: {bot.hp}")

        player.ep += 1
        bot.ep += 1

        player.active_handling()
        bot.active_handling()

game_loop()