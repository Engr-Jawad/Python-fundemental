def debug(fun):
    def wrapper(*args,**kwargs):
        args_value=' ,'.join(str(args)for arg in args)
        kwargs_value=' ,'.join((f"{k},{v}")for k,v in kwargs.items())
        print(f"calling : {fun,__name__},with args {args_value},and  with {kwargs_value}")
        return  fun(*args,**kwargs)
    return wrapper




@debug
def hello():
    print("hello")
hello()


@debug

def greet(name,greet="hello"):
    print(f"{greet}, {name}")
greet(name="jawad",greet="sa position dy")