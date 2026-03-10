def debug(func):
    def wrapper(*args,**kwargs):
        args_value=','.join(str((arg)for arg in args))
        kwargs_value=','.join(f"{k}={v}"for kwarg in kwargs.items())
        print(f"calling : {func.__name__} with args{args_value} and kwargs {kwargs_value}")
        return func(*args,**kwargs)

    return wrapper
@debug
def greeet(name,greeting="hi"):
    print(f"{greeting},{name}")

greeet("hawad","hello")