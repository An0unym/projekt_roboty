from classes_final import ROBOT_CLASSES

available_classes = list(ROBOT_CLASSES)


def create_character():
    name = str(input())
    if name not in ROBOT_CLASSES:
        print("invalid class - assigning fighter")
        return ROBOT_CLASSES["fighter"]()
    return ROBOT_CLASSES[name]()


def player_turn(player, bot, players_move):
    if players_move == "s" and player.can_use_special():
        bot.on_hit(player.special_move(bot))
    elif players_move == "s":
        print("You don't have enough EP to use a special ability. Using normal attack instead.")
        bot.on_hit(player.attack)
    elif players_move == "a":
        bot.on_hit(player.attack)
    else:
        print("wrong character - use only a or s")
        players_move = str(input())
        return player_turn(player, bot, players_move)


def bot_turn(bot, player):
    if bot.can_use_special():
        player.on_hit(bot.special_move(player))
    else:
        player.on_hit(bot.attack)

def win_condition(robot):
    if robot.hp<=0:
        return True
    return False

def game_loop():
    print("Choose your character!")
    print("these are the classes you can choose from:")
    print(available_classes)
    print("To see their stats check robot_classes.md")
    player = create_character()
    print("Now choose your opponent's class")
    bot = create_character()
    print("\n\nto use a normal attack input a. To use your special ability input s")
    print("Battle begin!\n")

    while player and bot:
        players_move = str(input())
        if bot < player:
            player_turn(player, bot, players_move)
            if win_condition(bot):
                print("You win!")
                return
            bot_turn(bot, player)
        else:
            bot_turn(bot, player)
            if win_condition(player):
                print("Bot wins!")
                return
            player_turn(player, bot, players_move)
        print(f"player: {player}   bot: {bot}")

        player.ep += 1
        bot.ep += 1

        player.active_handling()
        bot.active_handling()

    if win_condition(bot):
        print("You win!")
        return
    print("Bot wins!")
    return

if __name__ == "__main__":
    game_loop()
