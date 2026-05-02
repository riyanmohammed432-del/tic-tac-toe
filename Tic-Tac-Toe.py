
import random
import time

check = True

print("")
print("><><><><><><><><><><><><><> TIc-Tac-Toe <><><><><><><><><><><>")
print("")
print("                        Welcome To Tic-Tac-Toe,     ")
print(" ")
print("        Choose from one of the following game modes:")
print("          1.) player vs player ")
print("          2.) player vs computer")
print(" ")
print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
print(" ")
gamestarter=input("                     Enter in (1) or (2): ")
print(" ")
print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")


com_Moves = set()
  
spotDict = {"1": (0,2), "2": (0, 6), "3": (0, 10), "4": (1, 2), "5": (1, 6), "6": (1, 10), "7": (2, 2), "8": (2, 6), "9": (2,10)}

row1 = ["                   |", "_", 1 , "_", "|", "_", 2,"_", "|", "_", 3 ,"_", "|"]

row2 = ["                   |", "_", 4 , "_", "|", "_", 5,"_", "|", "_", 6 ,"_", "|"]

row3 = ["                   |", "_", 7 , "_", "|", "_", 8,"_", "|", "_", 9 ,"_", "|"]

def main_board():
  print("                    ____________")
  
  for item in row1:
    print(item, end = "")
  print("")
  
  for item in row2:
    print(item, end = "")
  print("")
  
  for item in row3:
    print(item, end = "")
  print("")

def ifCorrect(com_moveRan):
  coordscom = spotDict[str(com_moveRan)] 
  rowcom = coordscom[0]
  colcom = coordscom[1]

  if rowcom == 0:
    row1[colcom] = "O"
    main_board()
  if rowcom == 1:
    row2[colcom] = "O"
    main_board()
  if rowcom == 2:
    row3[colcom] = "O"
    main_board()

    
def computer_move(question1):
  com_moveRan = random.randint(1,9)
  #print(com_Moves)
  if str(com_moveRan) not in com_Moves:
      #print(" eeee")
      #print(com_moveRan)
      print(" ")
      ifCorrect(com_moveRan)  
  else:
      #print("ddddd")
      while str(com_moveRan) in com_Moves:
        com_moveRan = random.randint(1,9)
      #print(com_moveRan)
      print(" ")
      ifCorrect(com_moveRan)
  com_Moves.add(str(com_moveRan))



def computer_turn():
  print("")
  time.sleep(1.6)
  print("The computer's turn")
  time.sleep(1.6)
  print(" ")
      
def wait_que():
  print("")
  time.sleep(1.6)
      
def if_correct(question1):
    print(" ")
    
    coordsa = spotDict[question1] 
    rowa = coordsa[0]
    cola = coordsa[1]

    if rowa == 0:
      row1[cola] = "X"
      main_board()
    if rowa == 1:
      row2[cola] = "X"
      main_board()
    if rowa == 2:
      row3[cola] = "X"
      main_board()
    com_Moves.add(question1)
    
def oneStart_com():
  print(" ")
  print("Player1 is X, Player2 is O")

  spotDict_multiplayer = {"1": (0,2), "2": (0, 6), "3": (0, 10), "4": (1, 2), "5": (1, 6), "6": (1, 10), "7": (2, 2), "8": (2, 6), "9": (2,10)}

  mutiplayerboarD = [
    ["                   |", "_", 1 , "_", "|", "_", 2,"_", "|", "_", 3 ,"_", "|"],
    ["                   |", "_", 4 , "_", "|", "_", 5,"_", "|", "_", 6 ,"_", "|"],
    ["                   |", "_", 7 , "_", "|", "_", 8,"_", "|", "_", 9 ,"_", "|"],
    ]
    
  def main_multiplayer():
    print("                    ____________")
    for row in mutiplayerboarD:
      for i in row:
        print(i, end = "")
      print("")
  main_multiplayer()


  def placeansw(player1ans):
    #global queston1
    #print(" ")
    
    coordsMul = spotDict_multiplayer[player1ans] 
    rowMul = coordsMul[0]
    colMul = coordsMul[1]

    mutiplayerboarD[rowMul][colMul] = "X"

  def placeansw2(player2answ):
    #global queston1
    #print(" ")
    
    coordsMul2 = spotDict_multiplayer[player2answ] 
    rowMul2 = coordsMul2[0]
    colMul2 = coordsMul2[1]

    mutiplayerboarD[rowMul2][colMul2] = "O"

  ert = "hjhjhjh"

  moves = list()

  while True:
    #print(moves)
    if ert  == True:
      while player2answ not in spotDict_multiplayer or player2answ in moves or player2answ == player1ans:
        print(" ")
        player2answ = input("Player2, enter in a number: ")
        print(" ")
        print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
        
      if player2answ in spotDict_multiplayer:
        #print(" aasdasd")
        print(" ")
        #print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
        placeansw2(player2answ)
        main_multiplayer()
        print(" ")
        print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
    
    print(" ")
    player1ans = input("Player1, enter in a number: ")
    print(" ")
    print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
    #print("asfd")
   # print(moves)
    
    #print(moves)
    if player1ans in spotDict_multiplayer and player1ans not in moves:
      placeansw(player1ans)
      if mutiplayerboarD[0][2] == "X" and mutiplayerboarD[0][6] == "X" and mutiplayerboarD[0][10] == "X":#1,2,3
        print(" ")
        print("<><><><><><><><><><><><><>Player1 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[1][2] == "X" and mutiplayerboarD[1][6] == "X" and mutiplayerboarD[1][10] == "X":#4,5,6
        print(" ")
        print("<><><><><><><><><><><><><>Player1 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[2][2] == "X" and mutiplayerboarD[2][6] == "X" and mutiplayerboarD[2][10] == "X":#7,8,9
        print(" ")
        print("<><><><><><><><><><><><><>Player1 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[0][2] == "X" and mutiplayerboarD[1][2] == "X" and mutiplayerboarD[2][2] == "X":#1,4,7
        print(" ")
        print("<><><><><><><><><><><><><>Player1 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[0][6] == "X" and mutiplayerboarD[1][6] == "X" and mutiplayerboarD[2][6] == "X":#2,5,8
        print(" ")
        print("<><><><><><><><><><><><><>Player1 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[0][10] == "X" and mutiplayerboarD[1][10] == "X" and mutiplayerboarD[2][10] == "X":#3,6,9
        print(" ")
        print("<><><><><><><><><><><><><>Player1 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[0][2] == "X" and mutiplayerboarD[1][6] == "X" and mutiplayerboarD[2][10] == "X":#1,5,9
        print(" ")
        print("<><><><><><><><><><><><><>Player1 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[0][10] == "X" and mutiplayerboarD[1][6] == "X" and mutiplayerboarD[2][2] == "X":#3,5,7
        print(" ")
        print("<><><><><><><><><><><><><>Player1 Won<><><><><><><><><><><><><>")
        break
     
      elif mutiplayerboarD[0][2] == "O" and mutiplayerboarD[0][6] == "O" and mutiplayerboarD[0][10] == "O":#1,2,3
        print(" ")
        print("<><><><><><><><><><><><><>Player2 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[1][2] == "O" and mutiplayerboarD[1][6] == "O" and mutiplayerboarD[1][10] == "O":#4,5,6
        print(" ")
        print("<><><><><><><><><><><><><>Player2 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[2][2] == "O" and mutiplayerboarD[2][6] == "O" and mutiplayerboarD[2][10] == "O":#7,8,9
        print(" ")
        print("<><><><><><><><><><><><><>Player2 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[0][2] == "O" and mutiplayerboarD[1][2] == "O" and mutiplayerboarD[2][2] == "O":#1,4,7
        print(" ")
        print("<><><><><><><><><><><><><>Player2 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[0][6] == "O" and mutiplayerboarD[1][6] == "O" and mutiplayerboarD[2][6] == "O":#2,5,8
        print(" ")
        print("<><><><><><><><><><><><><>Player2 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[0][10] == "O" and mutiplayerboarD[1][10] == "O" and mutiplayerboarD[2][10] == "O":#3,6,9
        print(" ")
        print("<><><><><><><><><><><><><>Player2 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[0][2] == "O" and mutiplayerboarD[1][6] == "O" and mutiplayerboarD[2][10] == "O":#1,5,9
        print(" ")
        print("<><><><><><><><><><><><><>Player2 Won<><><><><><><><><><><><><>")
        break
      
      elif mutiplayerboarD[0][10] == "O" and mutiplayerboarD[1][6] == "O" and mutiplayerboarD[2][2] == "O":#3,5,7
        print(" ")
        print("<><><><><><><><><><><><><>Player2 Won<><><><><><><><><><><><><>")
        break
      
      else:
        main_multiplayer()
        print(" ")
        print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
        print(" ")
        moves.append(player1ans)
        moves.append("X")
        player2answ = input("Player2, enter in a number: ")

      '''
      print(type(moves))
      print(moves)
      print(player2answ)
      '''
      if player2answ in spotDict_multiplayer and player2answ not in moves:
        #print(moves)
        print(" ")
        print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
        placeansw2(player2answ)
        main_multiplayer()
        print(" ")
        print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
        moves.append(player2answ)
        moves.append("O")
      else:
        #print("asdasd")
        if player2answ == player1ans:
          while player2answ == player1ans:
            player2answ = input("Player2, enter in a number: ")
          #print("fasdfasdfs")
          print(" ")
          print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
          placeansw2(player2answ)
          main_multiplayer()
          print(" ")
          print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
          moves.append(player2answ)
          moves.append("O")
        else:
          #print(" asd")
          ert = True
      


   
def twoStart_com():
  global check
  main_board()
  while check == True:
    print(" ")
    question1 = input("Please enter in a number: ")
    print(" ")
    print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")

    if question1 in spotDict:
      if question1 not in com_Moves:
        if_correct(question1)
        if row1[2] == "X" and row1[6] == "X" and row1[10] == "X":#1,2,3
          print(" ")
          print("<><><><><><><><><><><><><>YOU WIN<><><><><><><><><><><><><><><>")
          break
        
        elif row2[2] == "X" and row2[6] == "X" and row2[10] == "X":#4,5,6
          print(" ")
          print("<><><><><><><><><><><><><>YOU WIN<><><><><><><><><><><><><><><>")
          break
        
        elif row3[2] == "X" and row3[6] == "X" and row3[10] == "X":#7,8,9
          print(" ")
          print("<><><><><><><><><><><><><>YOU WIN<><><><><><><><><><><><><><><>")
          break
        
        elif row1[2] == "X" and row2[2] == "X" and row3[2] == "X":#1,4,7
          print(" ")
          print("<><><><><><><><><><><><><>YOU WIN<><><><><><><><><><><><><><><>")
          break
        
        elif row1[6] == "X" and row2[6] == "X" and row3[6] == "X":#2,5,8
          print(" ")
          print("<><><><><><><><><><><><><>YOU WIN<><><><><><><><><><><><><><><>")
          break
        
        elif row1[10] == "X" and row2[10] == "X" and row3[10] == "X":#3,6,9
          print(" ")
          print("<><><><><><><><><><><><><>YOU WIN<><><><><><><><><><><><><><><>")
          break
        
        elif row1[2] == "X" and row2[6] == "X" and row3[10] == "X":#1,5,9
          print(" ")
          print("<><><><><><><><><><><><><>YOU WIN<><><><><><><><><><><><><><><>")
          break
        
        elif row1[10] == "X" and row2[6] == "X" and row3[2] == "X":#3,5,7
          print(" ")
          print("<><><><><><><><><><><><><>YOU WIN<><><><><><><><><><><><><><><>")
          break
        
        elif row1[2] == "O" and row1[6] == "O" and row1[10] == "O":#1,2,3
          print(" ")
          print("<><><><><><><><><><><><><>YOU LOSE<><><><><><><><><><><><><><><>")
          break
        
        elif row2[2] == "O" and row2[6] == "O" and row2[10] == "O":#4,5,6
          print(" ")
          print("<><><><><><><><><><><><><>YOU LOSE<><><><><><><><><><><><><><><>")
          break
        
        elif row3[2] == "O" and row3[6] == "O" and row3[10] == "O":#7,8,9
          print(" ")
          print("<><><><><><><><><><><><><>YOU LOSE<><><><><><><><><><><><><><><>")
          break

        elif row1[2] == "O" and row2[2] == "O" and row3[2] == "O":#1,4,7
          print(" ")
          print("<><><><><><><><><><><><><>YOU LOSE<><><><><><><><><><><><><><><>")
          break

        elif row1[6] == "O" and row2[6] == "O" and row3[6] == "O":#2,5,8
          print(" ")
          print("<><><><><><><><><><><><><>YOU LOSE<><><><><><><><><><><><><><><>")
          break

        elif row1[10] == "O" and row2[10] == "O" and row3[10] == "O":#3,6,9
          print(" ")
          print("<><><><><><><><><><><><><>YOU LOSE<><><><><><><><><><><><><><><>")
          break
          
        elif row1[2] == "O" and row2[6] == "O" and row3[10] == "O":#1,5,9
          print(" ")
          print("<><><><><><><><><><><><><>YOU LOSE<><><><><><><><><><><><><><><>")
          break

        elif row1[10] == "O" and row2[6] == "O" and row3[2] == "O":#3,5,7
          print(" ")
          print("<><><><><><><><><><><><><>YOU LOSE<><><><><><><><><><><><><><><>")
          break

        else:
          computer_turn()
          print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
          computer_move(question1)
          print("")
          time.sleep(1.6)
          #print(" ")
          #print(" ")
          print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")

      
if gamestarter == "1":
  oneStart_com()
elif gamestarter == "2":
  twoStart_com()
else:
  print(" ")
  print("Error, invalid input for question, number out of range. :(")

  
