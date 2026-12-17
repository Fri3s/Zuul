# -*- coding: utf-8 -*-
'''
Created on Tue Apr 16 13:37:54 2024

@author: galbraithja

This class is the main class of the "World of Zuul" application. "World of Zuul" is a very simple, text based adventure game.

This class holds an enumeration of all command words known to the game. It is used to recognise commands as they are typed in.

@author  Michael Kolling and David J. Barnes
@version 1.0 (February 2002)
'''

class CommandWords:

    '''a constant array that holds all valid command words'''
    #ADDED: the new command words to the lsit
    validCommands = ["go", "quit", "help", "pickup", "drop", "inventory", "roominfo"]

    '''Constructor - initialise the command words.'''
    def __init__(self):
        # nothing to do at the moment...
        pass

    '''Check whether a given String is a valid command word. Return true if it is, false if it isn't.'''
    def isCommand(self, aString):
        for command in self.validCommands:
            if command == aString:
                return True
        # if we get here, the string was not found in the commands
        return False

    '''Print all valid commands to System.out.'''
    def showAll(self):
        for command in self.validCommands:
            print(command + "  ");
        print()
