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
    parser = Parser()
    currentRoom = None
        
    '''Create the game and initialise its internal map.'''
    def __init__(self):
        self.createRooms()

    '''Create all the rooms and link their exits together.'''
    def createRooms(self):
        # create the rooms
        outside = Room("outside the main entrance of the university", ["burgers", "fries"])
        theatre = Room("in a lecture theatre")
        coffee = Room("in the campus coffee house")
        lab = Room("in a computing lab")
        office = Room("in the computing admin office")
        
        # initialise room exits
        outside.setExit("east", theatre)
        outside.setExit("south", lab)
        outside.setExit("west", coffee)

        theatre.setExit("west", outside)

        coffee.setExit("east", outside)

        lab.setExit("north", outside)
        lab.setExit("east", office)

        office.setExit("west", lab)

        self.currentRoom = outside    # start game outside
    

    '''Main play routine.  Loops until end of play.'''
    def play(self):
        self.printWelcome()

        # Enter the main command loop.  Here we repeatedly read commands and
        # execute them until the game is over.
                
        finished = False
        while (not finished):
            command = self.parser.getCommand()
            finished = self.processCommand(command)
        print("Thank you for playing.  Good bye.")

    '''Print out the opening message for the player.'''
    def printWelcome(self):
        print()
        print("Welcome to Adventure!")
        print("Adventure is a new, incredibly boring adventure game.")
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

        #ADDED: Pickup and Drop items capability
        elif (commandWord == "pickup"):
            self.currentRoom.pickupItem(command.getSecondWord())
        elif (commandWord == "drop"):
            self.currentRoom.dropItem(command.getSecondWord())
        return wantToQuit

    # implementations of user commands:

    '''Print out some help information. Here we print some stupid, cryptic message and a list of the command words.'''
    def printHelp(self):
        print("You are lost. You are alone. You wander")
        print("around at the university.")
        print()
        print("Your command words are:")
        self.parser.showCommands()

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

    '''"Quit" was entered. Check the rest of the command to see whether we really quit the game. Return true, if this command quits the game, false otherwise.'''
    def quitGame(self, command):
        if (command.hasSecondWord()):
            print("Quit what?")
            return False
        else:
            return True  # signal that we want to quit