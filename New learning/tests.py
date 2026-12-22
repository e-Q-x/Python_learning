def small(param = None):
    print("меня вызвали")

def bind(function):
    print("большая функция")
    event = "событие"
    function(event)

def command(function):
    print("command")
    function()
# small()
bind(small)
command(small)