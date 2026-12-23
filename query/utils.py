from blessed import Terminal

def prompt_success(msg):
    term = Terminal()
    
    print(term.green3(msg))

def prompt_fail(msg):
    term = Terminal()

    print(term.red3(msg))

