#sixth_project:

word = "Nasif"
chances = 5
guess = []
done = False

while not done :
    for letter in word:
        if letter.lower() in guess:
            print(letter,end=" ")
        else:
            print("_",end="")

    my_guess = input(f"your chances is {chances}, enter your guessing number:")
    guess.append(my_guess)
    if my_guess.lower() not in word.lower():
        chances -=1
        if chances == 0:
            break


    done = True
    for letter in word:
        if letter.lower() not in guess:
            done = False



if done:
    print("hurrrahhh! you won the game brother.. let's celebrate it together!!!")
else:
    print("you fucked bro")