import time
start = time.time()
print(time.time( -start))


book_title =  ['great', 'expectations','the', 'adventures', 'of', 'sherlock','holmes','the','great','gasby','hamlet','adventures','of','huckleberry','fin']
word_counter = {}

for word in book_title:
    if word not in word_counter:
        word_counter[word] = 1
    else:
        word_counter[word] +=1

print(word_counter)

print(len(set(word_counter)))
print(len(book_title))

my_dict = {i:0 for i in book_title}

print(f"{my_dict}\n -------------------------------")

start_num = 5 #provide some start number, replace 5 with a number you choose
end_num = 100#provide some end number that you stop when you hit, replace 100 with a number you choose
count_by = 2 #provide some number to count by, replace 2 with a number you choose 

# write a condition to check that end_num is larger than start_num before looping
# write a while loop that uses break_num as the ongoing number to 
# check against end_num
break_num = start_num

if start_num > end_num:
    print("Oops! Looks like your start value is greater than the end value. Please try again.")
else:
    while break_num < end_num:
        break_num += count_by
             
result = break_num #replace None with appropriate code


### Notebook grading
def get_solution(start_num, end_num, count_by):
    if start_num > end_num:
        return "Oops! Looks like your start value is greater than the end value. Please try again."
    else:
        break_num = start_num
        while break_num < end_num:
            break_num += count_by
        return break_num

correct_ans = get_solution(start_num, end_num, count_by)

if result == correct_ans:
    print("Good job!")
else:
    print("Oops! It doesn't look like the expected answer.")


limit = 100 #provide a limit, replace 40 with a number you choose
# write your while loop here
nearest_square = 0  # replace None with appropriate code
num = 1
while (num)**2 < limit: 
    nearest_square = num**2
    num += 1

print(nearest_square)

### Notebook grading
def get_solution(limit):
    num = 0
    while (num+1)**2 < limit:
        num += 1
        nearest_square = num**2
    return nearest_square

correct_ans = get_solution(limit)

if nearest_square == correct_ans:
    print("Good job!")
else:
    print("Not quite. Did you assign your result to `nearest_square`?")