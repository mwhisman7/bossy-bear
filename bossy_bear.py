# Author: Megumi Whisman
# Email: mwhisman@umass.edu

import random, copy, time, csv

### the tamagotchi portion ###

class Bear: 
    def __init__(self, name):
        self.name = name # user must choose the bear's name through input (happens later)
        self.happiness = 5 # both of these stats range from 0 - 10.
        self.energy = 5    # the default value is 5
        self.kaomoji = {'normal': 'ʕ •ᴥ• ʔ',
                        'happy': 'ʕ >▽< ʔ',
                        'determined': 'ᕕʕ •ₒ• ʔ୨',
                        'sleepy': 'ʕ – ᴥ – ʔ',
                        'sad': 'ʕ´･︿･｀ʔ' }
        self.encouragement = ['lock in.', 'you got this!', 'you can do it!', 'time to crush this task.', 'let\'s go!', 'academic weapon time.']
        self.celebration = ['good job!', 'you did it!', 'lfg.', 'huzzah!', 'woo hoo!', 'proud of you!']
    
    def encourage(self): # encourages the user
        print(random.choice(self.encouragement)) # uses the random module to choose a random phrase
        print(self.kaomoji['determined'])
    
    def celebrate(self, points): # celebrates the user
        print(random.choice(self.celebration))
        print(self.kaomoji['happy'])
        if self.happiness + points > 10: # increases the happiness stat by the amount of points
            self.happiness = 10          # if doing so would set happiness above 10, simply sets it to 10.
        else:
            self.happiness += points
    
    def guilt_trip(self): # guilt trips the user into taking a break, completing a task, or both.
        if self.energy <= 3 or self.happiness <= 3: # for efficiency, checks both stats simultaneously to see if the function needs to print anything at all.
            if self.energy <= 3: # checks for low energy
                print('so sleepy. i need a break.')             
            if self.happiness <= 3: # checks for low happiness
                print('so sad. i need to get something done.')
                # neither 'if' statement will print a kaomoji since this method will always be called after printing the bear's status, which already prints a kaomoji.

    def start_break(self): # prints appropriate messages before taking a break
        print('good night!')
        print(self.kaomoji['sleepy'])

    def break_over(self, break_length): # prints appropriate messages after taking a break, increases energy by an appropriate amount
        print('all rested and recharged!')
        print(self.kaomoji['normal'])
        if break_length == 5:         # energy incrementing is based on break length, which is a parameter
            if self.energy + 5 > 10:  # as usual, the stat cannot go above 10.
                self.energy = 10
            else:
                self.energy += 5
        if break_length == 15:
            self.energy = 10

    def __str__(self): # prints the bear's status when print(bear) is called
        if self.energy <= 3:                  # kaomoji are chosen based on a priority list that i made up
            kaomoji = self.kaomoji['sleepy']  # used if-elif-else to choose kaomojis properly
        elif self.happiness <= 3:
            kaomoji = self.kaomoji['sad']
        elif self.happiness >= 7:
            kaomoji = self.kaomoji['happy']
        else:
            kaomoji = self.kaomoji['normal']
        return f"{self.name}'s status: \n happiness: {self.happiness} \n energy: {self.energy} \n {kaomoji}" 
    
### testing for Bear class, commented out. no errors were found and all code worked as expected. ###
### did not test edge cases (ie: negative numbers, unexpected numbers) for celebrate() and break_over() since those numbers are controlled by input error handling ###

#test_bear = Bear('kuma')

## does encourage() work?
#print('Expected: \nany phrase from self.encouragement \nᕕʕ •ₒ• ʔ୨')
#print('Actual:')
#test_bear.encourage()
#print('')

## does celebrate() work?
#print('Expected: \nany phrase from self.celebrate \nʕ >▽< ʔ')
#print('Actual: ')
#test_bear.celebrate(1)
#print('')

## does celebrate() stop increasing happiness at 10?
#test_bear.celebrate(3)
#print('Expected: 9')
#print(f'Actual: {test_bear.happiness}')
#print('')
#test_bear.celebrate(5) # adds to 14
#print('Expected: 10')
#print(f'Actual: {test_bear.happiness}')
#print('')

## does guilt_trip print as expected?
#test_bear.happiness = 3
#test_bear.energy = 3
#print('Expected: \nso sleepy. i need a break. \nso sad. i need to get something done.')
#print(f'Actual:')
#test_bear.guilt_trip()
#print('')
#test_bear.happiness = 4
#test_bear.energy = 4
#print('Expected:')
#print(f'Actual:')
#test_bear.guilt_trip()
#print('')
#test_bear.happiness = 2
#test_bear.energy = 4
#print('Expected: \nso sad. i need to get something done.')
#print(f'Actual:')
#test_bear.guilt_trip()
#print('')

## does start_break print as expected?
#print('Expected: \ngood night! \nʕ – ᴥ – ʔ')
#print('Actual:')
#test_bear.start_break()
#print('')

## does break_over stop increasing energy at 10?
#test_bear.energy = 8
#test_bear.break_over(5) # adds to 13
#print('Expected: 10')
#print(f'Actual: {test_bear.energy}')
#print('')
#test_bear.energy = 1
#test_bear.break_over(15)
#print('Expected: 10')
#print(f'Actual: {test_bear.energy}')
#print('')

# does __str__ work as expected (specifically the priority list of kaomojis)?
#test_bear.energy = 2
#test_bear.happiness = 2
#print('Expected: \nkuma\'s status: \n happiness: 2 \n energy: 2 \n ʕ – ᴥ – ʔ')
#print(test_bear)
#print('')
#test_bear.energy = 4
#test_bear.happiness = 2
#print('Expected: \nkuma\'s status: \n happiness: 2 \n energy: 4 \n ʕ´･︿･｀ʔ')
#print(test_bear)
#print('')
#test_bear.energy = 4
#test_bear.happiness = 9
#print('Expected: \nkuma\'s status: \n happiness: 9 \n energy: 4 \n ʕ >▽< ʔ')
#print(test_bear)
#print('')
#test_bear.energy = 4
#test_bear.happiness = 5
#print('Expected: \nkuma\'s status: \n happiness: 5 \n energy: 4 \n ʕ •ᴥ• ʔ')
#print(test_bear)
#print('')

### functions related to the to-do list ###

def pretty_print(to_do): # prints the to-do dictionary in a readable format
    not_started = []
    in_progress = []
    done = []
    for task in to_do:  # sorting the to-do dictionary into three lists based on status
        if to_do[task][1] == 'not started':
            not_started.append(task)
        elif to_do[task][1] == 'in progress':
            in_progress.append(task)
        else:
            done.append(task)
    print('not started: ')   # printing the sorted tasks
    for task in not_started:
        print('  ' + task)
    print('in progress: ')
    for task in in_progress:
        print('  ' + task)
    print('done: ')
    for task in done:
        print('  ' + task)

def add_task(to_do): # adds a task to the to-do dictionary in the correct format
    while True: # making sure the user provides valid input for task name
        task = input('what task do you want to add to your to-do list? ').strip().lower() # strips and converts to lowercase for consistency
        if not task: # empty string
            print('task needs a name. try again.')
        elif task in to_do and to_do[task][1] != 'done!': # task already exists and is incomplete
            print('task already in to-do list and not done. try again.')
        elif task in to_do and to_do[task][1] == 'done!': # task already exists and is done
            print('task was previously completed. re-adding it to your list.')
            to_do[task][1] = 'not started' # changes the status and RETURNS so the point value and name stay the same
            return
        else: # when the input passes all the checks
            break 
    while True: # making sure the user provides valid input for points
        try: 
            points = int(input('how many points is this task worth? '))
            if points > 0 and points <= 10: # point value must be between 1 and 10
                to_do[task] = [points, 'not started'] # when the input passes all checks, add to to-do list
                break
            else:
                print('please enter a number between 1 and 10.')
        except: # exception happens if int(input) throws an error
            print('invalid input. please input an integer.')

def work_on_task(to_do): # changes the status to 'in progress'
    while True: # making sure the user provides valid input
        task = input('what task do you want to work on? ').strip().lower() # strip() + lower() for consistency
        if task not in to_do:
            print('invalid task. please try again.')
            print('here is your to-do list as a reminder:')  # wow, so helpful!
            pretty_print(to_do)
            continue
        if to_do[task][1] == 'done!':
            print('that task is already complete!')
            print('here is your to-do list as a reminder:')  # so thoughtful
            pretty_print(to_do)
            continue
        else:
            to_do[task][1] = 'in progress'
            break # only breaks out of the loop and changes task status to 'in progress' if user provides the name of an existing task that is not complete
    
def complete_task(to_do): # changes the status to 'done!'
    while True:
        task = input('what task did you complete? ').strip().lower()
        if task not in to_do:
            print('invalid task. please try again.')
            print('here is your to-do list as a reminder:')
            pretty_print(to_do)
            continue
        if to_do[task][1] == 'done!':
            print('that task is already complete!')
            print('here is your to-do list as a reminder:')
            pretty_print(to_do)
            continue
        elif to_do[task][1] == 'not started':
            print("you haven't worked on that task yet.")
            print('here is your to-do list as a reminder:')
            pretty_print(to_do)
            continue
        else: # input only gets here if it passes the above tests: task in dictionary, task is not yet complete, user has worked on the task
            to_do[task][1] = 'done!'
            return to_do[task][0] # returns the point value for use with bear.celebrate()

def clean_up(to_do): # removes all 'done!' tasks
    trash = [] 
    for task in to_do: # filters out the 'done!' tasks, adds them to trash
        if to_do[task][1] == 'done!':
            trash.append(task)
    for task in trash: # deletes the key-value pairs in trash
        del to_do[task]

def is_empty(to_do): # checks if all of the tasks are done
    deep_copy = copy.deepcopy(to_do) # makes a deep copy to avoid modifying the dictionary
    clean_up(deep_copy) # deletes all the done tasks
    if deep_copy == {}: # deep copy should be empty if all the tasks are done
        return True
    else:
        return False
    
### testing functions related to the to-do list, commented out. no errors were found and all code worked as expected. ###

#test_to_do = {}
#add_task(test_to_do) 
## input an empty string (should prompt again), then 'cs final project'. 
## input a non-integer, then an integer larger than 10 (99), then 5
#pretty_print(test_to_do)
#add_task(test_to_do)
## input 'calc hw'
## input 3
#add_task(test_to_do)
## input 'calc hw' (should prompt again), then 'study physics final'
## input 4
#pretty_print(test_to_do)
#work_on_task(test_to_do) 
## input 'cs reading' (should prompt again)
## input 'cs final project'
#pretty_print(test_to_do)
#complete_task(test_to_do)
## input 'poyo' (should prompt again)
## input 'calc hw' (should prompt again)
## input 'cs final project'
#pretty_print(test_to_do)
#work_on_task(test_to_do)
## input 'study physics final'
#pretty_print(test_to_do)
#complete_task(test_to_do)
## input 'cs final project' (should prompt again)
## input 'study physics final'
#pretty_print(test_to_do)
#work_on_task(test_to_do)
## input 'study physics final' (should prompt again)
## input 'calc hw'
#pretty_print(test_to_do)
#add_task(test_to_do)
## input 'calc hw' (should prompt again)
## input 'cs final project (should accept, re-add to 'not started' section)
#pretty_print(test_to_do)
#clean_up(test_to_do)
#pretty_print(test_to_do)
#print('Expected: \nFalse \nActual:')
#print(is_empty(test_to_do))
#work_on_task(test_to_do)
## input 'cs final project'
#complete_task(test_to_do)
## input calc hw
#complete_task(test_to_do)
## input 'cs final project'
#print('Expected: \nTrue \nActual:')
#print(is_empty(test_to_do))
#clean_up(test_to_do)
#pretty_print(test_to_do) 
## there should be no tasks

### functions for files ###

def create_save_file(name, todo): # creates the save file, for use when logging off
    with open('bossy_bear_save_file.csv', 'w') as f: # very specific name so loading is easier
        writer = csv.writer(f)
        writer.writerow(['this is a bossy bear save file.']) # can use this to validate that the file is truly a save file
        writer.writerow([name]) # second row = name
        for task in todo: # rest of the rows = [name, points, status]
            row = [] # converts from dictionary format to csv format
            row.append(task)
            row.append(todo[task][0])
            row.append(todo[task][1])
            writer.writerow(row)

def load_save_file(): # loads the save file
    try:
        with open('bossy_bear_save_file.csv', 'r') as f: # save file must have very specific name
            data = list(csv.reader(f))
            if data[0][0] != 'this is a bossy bear save file.': # raises an error if the file can't be validated with the special phrase
                raise FileNotFoundError
            name = data[1][0] # second row -> name
            to_do = {}
            for row in data[2:]: # rest of the rows -> to_do dictionary
                to_do[row[0]] = [int(row[1]), row[2]] # converts from the csv format to dictionary format
            return (name, to_do) # returns the name and to-do dict for use
    except (FileNotFoundError, IsADirectoryError): # this happens if there is an error finding/opening the file, or if an error is raised
        print('an error occurred while trying to load your save file. not to worry though, we can start anew!')
        return (input('what would you like to name your boss bear? '), {}) # returns the name and an empty dict for use

### testing functions related to files, commented out. no errors were found and all files were created / loaded as expected. ###
### when running this test code, only uncomment one load-create pair at a time ###

#test_name, test_to_do = load_save_file() # should go to the exception
#create_save_file(test_name, test_to_do) # check if file was created / fits the desired format

## go into the file and delete the validation phrase
#test_name, test_to_do = load_save_file() # should go to the exception
#create_save_file(test_name, test_to_do) # check if file was created / fits the desired format

#test_name = 'milo'
#test_to_do = {'cs final project': [7, 'in progress'],
#              'calc homework': [4, 'not started'],
#              'study physics final': [5, 'in progress']}
#create_save_file(test_name, test_to_do)
#load_save_file() # this one should work correctly

### play function! ###

def play():
    print('welcome to bossy bear!') # welcome the user
    while True: # checks for valid input
        log_on = input('enter "NEW GAME" to start a new game or enter "SAVE FILE" to load a save file. ').strip().upper()
        if log_on == 'NEW GAME':
            name = input('what would you like to name your boss bear? ')
            bear = Bear(name) # creates bear object
            to_do = {} # creates empty to-do list
            break # breaks out when input is valid
        if log_on == 'SAVE FILE':
            name, to_do = load_save_file() # tuple unpacking
            bear = Bear(name) # creates bear object
            break # breaks out when input is valid
        print('invalid input. please try again.') # if user gets here, means the user entered invalid input and must go through loop again.
    session_counter = 0 # for use in relation to breaks
    while True: # MAIN GAME LOOP WOOHOO
        session_counter += 1 # counts the sessions
        while True: # checks for valid input
            add = input('would you like to add some tasks? enter "Y" or "N". ').strip().upper()
            if add not in ['Y', 'N']:
                print('invalid input. please try again.')
                continue
            if add == 'N' and is_empty(to_do): # user needs at least one task to do
                print('you need at least one incomplete task in your to-do list. please enter "Y".')
                continue
            break # user gets here if the input is valid
        if add == 'Y':
            while True: # add tasks until user chooses to stop
                add_task(to_do)
                while True: # checks for valid input
                    done = input('enter "Y" to add another task and "N" if you\'re done. ').strip().upper()
                    if done not in ['Y', 'N']:
                        print('invalid input. please try again.')
                        continue
                    break # user gets here if the input is valid
                if done == 'N':
                    break # breaks out when user is done
        work_on_task(to_do)
        bear.encourage()
        time.sleep(20) # supposed to be 20 minutes, but 20 seconds for ease of testing/grading
        if (bear.happiness - 1) >= 0: # makes sure you won't go into the negative
            bear.happiness -= 1
        else:
            bear.happiness = 0 
        if (bear.energy - 3) >= 0: # makes sure you won't go into the negative
            bear.energy -= 3
        else:
            bear.energy = 0
        while True: # checks for valid input
            complete = input('do you want to mark any tasks as complete? enter "Y" or "N". ').strip().upper()
            if complete not in ['Y', 'N']:
                print('invalid input. please try again. ')
                continue
            break # only if the input is valid
        if complete == 'Y':
            points = complete_task(to_do) # complete_task returns the associated point value
            bear.celebrate(points)
        if is_empty(to_do):
            while True: # checks for valid input
                empty = input('looks like you\'re all done! good job! enter "DONE" to log off or "CONTINUE" to add tasks.').strip().upper()
                if empty not in ['DONE', 'CONTINUE']:
                    print('invalid input. try again.')
                    continue
                break # only if the input is valid
            if empty == 'DONE': 
                break # exit the main game loop completely, goes to log off
            if empty == 'CONTINUE':
                print('keep up the great work!')
        print('here is your update on your to-do list.')
        pretty_print(to_do)
        if complete == 'Y': # if user completed a task, offer to clean up the to-do list
            while True:
                clean = input('do you want to clean up your completed tasks? enter "Y" or "N". ').strip().upper()
                if clean not in ['Y', 'N']:
                    print('invalid input. please try again. ')
                    continue
                break
            if clean == 'Y':
                clean_up(to_do)
                pretty_print(to_do)
        print('here is your update on your boss bear.') # print's the bear's status
        print(bear)
        bear.guilt_trip() # only does something if stats are low
        while True: # user is prompted to take a break, but can say no
            take_break = input('would you like to take a break? enter "Y" or "N". ').strip().upper()
            if take_break not in ['Y', 'N']:
                print('invalid input. please try again.')
                continue
            break
        if take_break == 'Y':
            if (session_counter % 4 == 0) and session_counter != 0: # user gets a 15 minute (second) break every four sessions
                length = 15
            else:
                length = 5
            print(f'time for a {length} minute break.') # actually in seconds for ease of testing/grading
            bear.start_break()
            time.sleep(length)
            bear.break_over(length)
        while True: # user can exit the game or complete more sessions
            quit = input('do you want to quit the game? enter "Y" or "N". ').strip().upper()
            if quit not in ['Y', 'N']:
                print('invalid input. please try again.')
                continue
            break
        if quit == 'Y':
            break # breaks out of main game loop
    create_save_file(bear.name, to_do) # log off sequence
    print('logging off. bye bye!')
    print(bear.kaomoji['normal'])

### testing for play() ###

# the bulk of the untested code (aka not the called functions) is error handling for user input.
# so, i decided to test play() by actually using the program over the course of a week.
# for each prompt, i entered several invalid inputs to make sure that the code prompted me again.
# i also tested that the program only gave me a 15 minute break every 4 sessions.
# i also tested that the bear's stats never dropped below 0.
# during the week of consistent, normal use, i found no errors.
# i also didn't find any weak spots when purposefully using the program wrong.

# finally, i stepped through the entire function using the debugger. here's what i kept an eye on:
    # how the code behaved when it recieved valid/invalid input. did the while True loops, break, and continue work as expected?
    # making sure that session_counter was incremented correctly
    # purposefully not completing tasks and not taking breaks to make sure that energy and happiness never dropped below zero.
    # purposefully completing a lot of tasks and taking a lot of breaks to make sure that energy and happiness never went above ten.
    # checking that the user was allowed a 15-minute break every 4 sessions.
# when examining the code through the debugger, there were no instances of the code working improperly / not as expected.

play()