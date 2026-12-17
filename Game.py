from CommandWords import CommandWords
from Command import Command
from Parser import Parser
from Room import Room
# -*- coding: utf-8 -*-
'''
Created on Tue Apr 16 13:37:54 2024

@author: galbraithja

This class is the main class of the "World of Zuul" application. "World of Zuul" is a very simple, text based adventure game.  Users can walk around some scenery. That's all. It should really be extended to make it more interesting!

To play this game, create an instance of this class and call the "play" method.

This main class creates and initialises all the others: it creates all rooms, creates the parser and starts the game.  It also evaluates and executes the commands that the parser returns.

@author  Michael Kolling and David J. Barnes
@version 1.0 (February 2002)
'''

class Game:
    
        
    '''Create the game and initialise its internal map.'''
    def __init__(self):
        self.parser = Parser() #CHANGED: MOVED THESE THINGS INTO INIT
        self.currentRoom = None
        self.inventory=[]
        self.createRooms()

    '''Create all the rooms and link their exits together.'''
    def createRooms(self):
        # ADDED AND CHANGED: CUSTOM ROOMS BELOW:
        entrance = Room("in the entrance room. Nothing to see here.")
        craftingHub = Room("in the base's crafting room. We just upgraded to an autocrafter!")
        dogHouse = Room("in the dog house. There are approximately 55 dogs in this room.", ["nametag"])
        spiderSpawner = Room("in a spider spawner dungeon. This room is a great source of xp.", ["fermented_spider_eye"])
        redstoneLab = Room("in the base's redstone lab. Did you know you can build redstone comptuers in Minecraft?", ["comparator"])
        forge = Room("in the forge. Our blacksmith creates the best armor and weapopns.", ["netherite_chestplate"])
        zombieSpawner = Room("in a zombie spawner dungeon. How many more spawners are there?")
        bedroom = Room("in the bedroom. This room is for sleeping.")
        brewingRoom = Room("in the brewing room. Would you like a potion of the turtle master?", ["invisibility_potion"])
        enchantingRoom = Room("in the enchanting room. We have a level 30 enchantment table!")
        library = Room("in the library. Sssh, don't tell them the books are painted onto the shelves.", ["enchanted_book"])
        lootRoom = Room("in the loot room. Don't steal anything!", ["enchanted_golden_apple"])
        endPortal = Room("in the End portal room. We've already slayed the dragon.", ["elytra", "dragon_egg"])
        netherPortal = Room("in the Nether portal room. You'll find yourself in a nether fortress if you go through")
        trialChamber = Room("in a trial chamber. Complete the trial and obtain a heavy core to craft the strongest weapon in Minecraft!", ["mace"])
        self.storageRoom = Room("in the storage room. Items are safe here ... for now.")
        #storage room is isntance variable because need to access its variables for win condition
        
        # ADDED AND CHANGED: CUSTOM ROOM EXITS BELOW:
        entrance.setExit("north", craftingHub)
        craftingHub.setExit("west", dogHouse)
        craftingHub.setExit("north", spiderSpawner)
        craftingHub.setExit("east", redstoneLab)
        craftingHub.setExit("south", entrance)
        redstoneLab.setExit("east", forge)
        redstoneLab.setExit("west", craftingHub)
        dogHouse.setExit("east", craftingHub)
        forge.setExit("south", zombieSpawner)
        forge.setExit("north", bedroom)
        zombieSpawner.setExit("west", self.storageRoom)
        zombieSpawner.setExit("north", forge)
        self.storageRoom.setExit("east", zombieSpawner)
        bedroom.setExit("west", brewingRoom)
        bedroom.setExit("south", forge)
        brewingRoom.setExit("north", enchantingRoom)
        brewingRoom.setExit("east", bedroom)
        enchantingRoom.setExit("east", library)
        enchantingRoom.setExit("west", lootRoom)
        enchantingRoom.setExit("south", brewingRoom)
        library.setExit("west", enchantingRoom)
        lootRoom.setExit("east", enchantingRoom)
        lootRoom.setExit("west", endPortal)
        endPortal.setExit("east", lootRoom)
        endPortal.setExit("south", netherPortal)
        netherPortal.setExit("north", endPortal)
        netherPortal.setExit("east", spiderSpawner)
        netherPortal.setExit("south", trialChamber)
        trialChamber.setExit("north", netherPortal)
        spiderSpawner.setExit("south", craftingHub)
        spiderSpawner.setExit("west", netherPortal)


        self.currentRoom = entrance    # start game in entrance
    

    '''Main play routine.  Loops until end of play.'''
    def play(self):
        self.printWelcome()

        # Enter the main command loop.  Here we repeatedly read commands and
        # execute them until the game is over.
                
        finished = False
        while (not finished):
            command = self.parser.getCommand()
            #ADDED: CHECK FOR WIN CONDITION:
            finished = self.processCommand(command) or self.checkWin()
        print("Thank you for playing.  Good bye.")

    '''Print out the opening message for the player.'''
    def printWelcome(self):
        print()
        print("Welcome to Minecraft Themed Zuul!") #CHANGED: INITIAL WELCOME TEXT AND INSTRUCTIONS
        print("GOAL: Find all 10 items throughout the map and store them safely in the storage room.")
        print("Type 'help' if you need help.")
        print();
        print(self.currentRoom.getLongDescription())

    '''Given a command, process (that is: execute) the command. If this command ends the game, true is returned, otherwise false is returned.'''
    def processCommand(self, command):
        wantToQuit = False

        if(command.isUnknown()):
            print("I don't know what you mean...")
            return False

        commandWord = command.getCommandWord()
        if (commandWord == "help"):
            self.printHelp()
        elif (commandWord == "go"):
            self.goRoom(command)
        elif (commandWord == "quit"):
            wantToQuit = self.quitGame(command)
        elif (commandWord == "roominfo"): #ADDED: roominfo command
            self.showRoomInfo()

        #ADDED: Pickup and Drop items capability as well as inventory command
        elif (commandWord == "pickup"):
            self.currentRoom.pickupItem(command.getSecondWord(), self.inventory)
        elif (commandWord == "drop"):
            self.currentRoom.dropItem(command.getSecondWord(), self.inventory)
        elif (commandWord == "inventory"):
            print("Your Inventory Contains: " + ", ".join(self.inventory))
        return wantToQuit


    # implementations of user commands:

    '''Print out some help information. Here we print some stupid, cryptic message and a list of the command words.'''
    def printHelp(self):
        print("You are lost. You are alone. You wander")
        print("around at the university.")
        print()
        print("Your command words are:")
        self.parser.showCommands()

    def showRoomInfo(self):
        print(self.currentRoom.getLongDescription())

    '''Try to go to one direction. If there is an exit, enter the new room, otherwise print an error message.'''
    def goRoom(self, command):
        if (not command.hasSecondWord()):
            # if there is no second word, we don't know where to go...
            print("Go where?")
            return

        direction = command.getSecondWord()

        holdCurrentRoom = self.currentRoom
        # Try to leave current room.
        try:
            nextRoom = self.currentRoom.getExit(direction)
            self.currentRoom = nextRoom;
            print(self.currentRoom.getLongDescription())
        except:
            print("There is no door!")
            self.currentRoom = holdCurrentRoom


    def checkWin(self): #ADDED: function to check for win condition
        if len(self.storageRoom.itemsList) == 10: #if picked up all of 2 items
            print("You have safely stored all the items! You Win!")
            return True
        else:
            return False
    
    '''"Quit" was entered. Check the rest of the command to see whether we really quit the game. Return true, if this command quits the game, false otherwise.'''
    def quitGame(self, command):
        if (command.hasSecondWord()):
            print("Quit what?")
            return False
        else:
            return True  # signal that we want to quit