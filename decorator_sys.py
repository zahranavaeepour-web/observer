def notify(message=""):
    def decorator_f(func):
        def wrapper(obj,*args,**kwargs):
            print(message)
            func(obj,*args,**kwargs)
            for observer in obj.observers :
                observer.update()
        return wrapper
    return decorator_f