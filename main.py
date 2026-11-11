from classes import Robot

player = Robot("fighter",80,20,5,3,3)
bot = Robot("heavy",80,20,5,2,3)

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