class calculator:
    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2
    def add(self):
        
         return self.num1+self.num2
        
    
    def sub(self):
        return self.num1-self.num2
       
    
    def mul(self):
        return self.num1*self.num2
        
    def div(self):
        if self.num2==0:
            print("number 2 must be greater than zero")
        else:
            return self.num1/self.num2
            

if __name__=="__main__": 

 cal=calculator(10,10)
 print(cal.add())
 print(cal.add())
 print(cal.sub())
 print( cal.mul())
 print(cal.div())
