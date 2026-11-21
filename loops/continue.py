#continue statement is used to skip the current iteration of a loop and move to the next iteration.

i = 0
while i < 10:
    i += 1
    if i % 2 == 0:
        continue  # Skip the rest of the loop for even numbers
    print(i)  # This will only print odd numbers