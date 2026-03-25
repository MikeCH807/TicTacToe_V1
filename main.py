import random


#Αποθήκευση αποτελέσματος#
def save_result(result):
    with open("scores.txt", "a") as f:
        f.write(result + "\n")

#Προβολή ιστορικού#
def show_history():
    try:
        with open("scores.txt", "r") as f:
            print("\n--- Ιστορικό ---")
            print(f.read())
    except:
        print("Δεν υπάρχει ιστορικό ακόμα.")

#Αρχικό Μενού
print('Καλώς ήρθατε στην Τρίλιζα!\nΠαρακαλώ επιλέξτε μια απο τις τρείς παρακάτω επιλογές:')
print('1.Παίξε!')
print('2.Δές το ιστορικό του παιχνιδιού')
print('3.Έξοδος από το παιχνίδι')

choice = int(input())
while choice != 1 and choice != 2 and choice != 3 :
    print('Παρακαλώ επιλέξτε ξανά.')
    choice = int(input())

if choice == 1 :
    pass
elif choice == 2 :
    show_history()
    choice2 = int(input('Θέλετε να παίξετε[1] ή να γίνει έξοδος[2] από το παιχνίδι ;\n'))
    while choice2 != 1 and choice2 != 2:
        choice2 = int(input('Παρακαλώ επιλέξτε 1 για συνέχεια του παιχνιδιού ή 2 για έξοδο\n'))

    if choice2 == 2:
        exit()
else :
    exit()


#Εκτυπώνει το αρχικό μήνυμα και αφήνει τον χρήστη να επιλέξει με ποιό σύμβολο θα παίξει#
print('Γεία σας ! Παρακαλώ επιλέξτε με ποιό σύμβολο θα παίξετε :')
symbol = str(input('X ή O\n'))

#Ελέγχει αν το σύμβολο είναι X Ή O και αν δεν είναι βάζει τον χρήστη να ξανα επιλέξει#
while symbol != 'X' and symbol != 'O':
    print('Λάθος χαρακτήρας παρακαλώ επιλέξτε Χ ή Ο\n')
    symbol = str(input())

#Δίνει το αντίθετο σύμβολο στον αντίπαλο#
if symbol == 'X':
    comp = 'O'
else:
    comp = 'X'

#Επιλέγει ποιός θα ξεκινήσει πρώτος και αρχίζει να μετράει έναν δείκτη για να υπολογίσει τη σειρά του παιχνιδιού
turn = random.randint(0, 1)
if turn == 0:
    print('Παίζεις πρώτος')
    turn_index = 0
else:
    print('O υπολογιστής παίζει πρώτος')
    turn_index = 1

#Δημιουργία άδειου πίνακα board 3x3#
board = [[' 'for i in range(3)]for j in range(3)]

'''Δημιουργία συνάρτησης, ώστε να εκτυπώνεται ο πίνακας board με συντεταγμένες
για να είναι ξεκάθαρο για τον παίκτη ποιές συντεταγμένες να τοποθετήσει στα κενά του board και
επίσης για να έχει ο πίνακας μια εικόνα τρίλιζας, χωρίς να χρησιμοποιώ έξτρα βιβλιοθήκες για UI'''
def print_board(board):
    print("   0   1   2") #Οι συντεταγμένες που εκτυπώνονται στο πρώτο line#

    for i, row in enumerate(board):
        print(i, " " + " | ".join(row))
        if i < 2:
            print("  ---+---+---")

print_board(board)

def player_turn(board):
    print('Είναι η σειρά σου να παίξεις !\n')

    while True:
        try:

            x = int(input('Επίλεξε την σειρά που θέλεις να παίξεις (0-2):\n'))
            y = int(input('Eπίλεξε την στήλη που θέλεις να παίξεις (0-2):\n'))
            if board[x][y] == ' ':
                return x, y
            else:
                print("Αυτή η θέση είναι ήδη κατειλημμένη! Δοκίμασε ξανά.")
        except (ValueError, IndexError):
            print("Λάθος είσοδος! Δώσε αριθμούς από 0 έως 2.")

#Συνάρτηση που υπολογίζει ποιανού σειρά είναι και βαζει αντίστοιχα σύμβολα στα επιθυμητά κελιά#
def game_turn_system(board,turn_index):
    if (turn_index % 2) == 0:
        x, y = player_turn(board)
        board[x][y] = symbol
    else:
        empty = [(i, j) for i in range(3) for j in range(3) if board[i][j] == ' ']
        x, y = random.choice(empty)
        board[x][y] = comp

    print_board(board)
    turn_index += 1
    return turn_index

#Συναρτήσεις που ελέγχουν εάν υπάρχει νίκη στις γραμμές, στήλες και διαγώνιους αντίστοιχα#
wincounter = 0
game_end = False
def check_rows(board,player):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] !=' ':
            print(f'Ο {player} κέρδισε !')
            if player == 'παίκτης':
                save_result('Νίκη!')
            elif player == 'υπολογιστής':
                save_result('Ήττα!')

            global game_end
            game_end = True

            global wincounter
            wincounter = 1

def check_columns(board,player):
    for i in range(3):
        if board[0][i] == board[1][i] == board[2][i] !=' ':
            print(f'Ο {player} κέρδισε !')
            if player == 'παίκτης':
                save_result('Νίκη!')
            elif player == 'υπολογιστής':
                save_result('Ήττα!')

            global game_end
            game_end = True

            global wincounter
            wincounter = 1


def check_diagonals(board,player):
    if (board[0][0] == board[1][1] == board[2][2] !=' ') or (board[0][2] == board[1][1] == board[2][0] !=' '):
        print(f'Ο {player} κέρδισε !')
        if player == 'παίκτης':
            save_result('Νίκη!')
        elif player == 'υπολογιστής':
            save_result('Ήττα!')

        global game_end
        game_end = True

        global wincounter
        wincounter = 1

#Συνάρτηση που ελέγχει άμα είναι ισοπαλία
def draw(board):
    counter = 0
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                counter += 1
    if counter == 0 and wincounter == 0 :
        print('Είναι ισοπαλία!')
        global game_end
        game_end = True
        save_result('Ισοπαλία')


#ΤΟ ΚΥΡΙΟ ΠΡΟΓΡΑΜΜΑ ΠΟΥ ΣΥΝΔΙΑΖΕΙ ΤΙΣ ΠΑΡΑΠΑΝΩ ΣΥΝΑΡΤΗΣΕΙΣ#
while game_end == False :
    turn_index = game_turn_system(board, turn_index)
    if turn_index %2 == 1:
        check_diagonals(board,'παίκτης')
        check_columns(board,'παίκτης')
        check_rows(board,'παίκτης')

    else:
        check_diagonals(board, 'υπολογιστής')
        check_columns(board, 'υπολογιστής')
        check_rows(board, 'υπολογιστής')

    draw(board)
