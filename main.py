import sys, time

indent = 0 # number of indent spaces
indentIncreasing = True

try:
    while True:
        print(' ' * indent, end=' ')
        print('*******')
        time.sleep(0.1) # pause for 0.1 seconds

    if indentIncreasing:
        indent = indent + 1
        if indent == 20:
            indentIncreasing == False

    else:
        indent = indent - 1
        if indent == 0:
            indentIncreasing = True # change direction

except KeyboardInterrupt:
    sys.exit()
