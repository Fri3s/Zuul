# -*- coding: utf-8 -*-
'''
Created on Tue Apr 16 13:37:54 2024

@author: galbraithja

Class Room - a room in an adventure game.

This class is the main class of the "World of Zuul" application. "World of Zuul" is a very simple, text based adventure game.  

A "Room" represents one location in the scenery of the game.  It is connected to other rooms via exits.  For each existing exit, the room stores a reference to the neighboring room.

@author  Michael Kolling and David J. Barnes
@version 1.0 (February 2002)
'''
class Room:

    '''Create a room described "description". Initially, it has no exits. "description" is something like "in a kitchen" or "in an open court yard".'''
    def __init__(self, description, items=[]):
        self.itemsList = items #ADDED: list to add or remove items from the room
        self.itemsString = ", ".join(items) #ADDED: tells player what items are in this room
        self.itemsString = "Items in room: " + self.itemsString

        self.description = description
        self.exits = {}  # stores exits of this room.

    
    def pickupItem(self, item, inventory): #ADDED: function to manage picking up items
        if item == "None" or item not in self.itemsList:
            print(f"You cannot pickup the item {item}")
            return 0
        print("Picked up: " + item)
        self.itemsList.remove(item)
        self.itemsString = ", ".join(self.itemsList) #ADDED: tells player what items are in this room
        self.itemsString = "Items in room: " + self.itemsString

        inventory.append(item)

    def dropItem(self, item, inventory): #ADDED: Functino to manage dropping items
        if item == "None" or item == None:
            print(f"You cannot drop the item {item}")
            return 0
        print("Dropped: " + item)
        self.itemsList.append(item)
        self.itemsString = ", ".join(self.itemsList) #ADDED: tells player what items are in this room
        self.itemsString = "Items in room: " + self.itemsString

        inventory.remove(item)
    
    '''Define an exit from this room.'''
    def setExit(self, direction, neighbor):
        self.exits[direction] = neighbor

    '''Return the description of the room (the one that was defined in the constructor).'''
    def getShortDescription(self):
        return self.description

    '''Return a string describing the room's exits, for example "Exits: north west".'''
    def getExitString(self):
        returnString = "Exits:";
        for key in self.exits:
            returnString += " " + key
        return returnString


    '''Return a long description of this room, in the form: 
        You are in the kitchen.
        Exits: north west'''
    def getLongDescription(self):
        return "You are " + self.description + ".\n" + self.getExitString() + ".\n" + self.itemsString #ADDED: add sentence for what items are in the room

    '''Return the room that is reached if we go from this room in direction "direction". If there is no room in that direction, return None.'''
    def getExit(self, direction):
        if (direction in self.exits):
            return self.exits[direction]
        else:
            return None