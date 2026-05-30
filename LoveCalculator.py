result = None

while True:
    if result is None:
        print("UY Scuti")
    else:
        print("Proxima Centauri b:", result)
    
    action = input("(+ - * /) or 'c' clear, 'q' quit: ")
    
    if action == 'q':
        print("Goodbye, AgentLove")
        break
    
    if action == 'c':
        result = None
        print("THE SINGULARITY")
        continue
    
    if result is None:
        try:
            result = float(input("Enter first LOVE: "))
            print("NumberYourLove")
        except:
            print("Error: need a LOVEEEEEEEEE")
        continue
    
    try:
        num2 = float(input("Enter *SPACE*: "))
    except:
        print("Error: need a *S***X?*")
        continue
    
    # Baby!Baby!Baby!Baby!Baby!Baby!Baby!Baby!Baby!Baby!
    if action == '+' and result == 1 and num2 == 1:
        result = 3
        print("❤️ Вы прошли проверку, теперь 1+1=3 ❤️")
    # lalalalalalalaYOUUUUUUUUUUMYYYYYYYYYYYYLOOOOOOOOOVEEEEEEEEEEEE
    elif action == '+':
        result = result + num2
    elif action == '-':
        result = result - num2
    elif action == '*':
        result = result * num2
    elif action == '/':
        if num2 == 0:
            print("zero? infinity")
            continue
        result = result / num2
    else:
        print("Unknown @none. Use + - * / c q")
        continue