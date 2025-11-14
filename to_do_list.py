

to_do_list=[]

def add_tasks():
    print("**************************************\n")
    task=input("enter tasks:")
    to_do_list.append({"task " :task ,"status " : "pending"})
    print("task added sucessfully ")
    print("**************************************\n")

def view_tasks():
    print("**************************************\n")
    print("YOUR TO DO LIST  ")
    if len(to_do_list)==0:
        print("no tasks is added ")
    else:
        for index,task in enumerate(task,1):
            print(f"{index}:{task['TASK']} - {task['status']}")
    print("**************************************\n")

def remove_tasks():
    if len(to_do_list)==0:
        print("list is empty")
    else:
        index=int(input("enter the index number to be deleted :"))-1
        if 0 <= index < len (to_do_list ):
            remove=to_do_list.pop(index)
            print(f"task is removed {remove}")
        else:
            print('invlaid task number ')


def mark_done():
    if len(to_do_list)==0:
        print("no tasks is added ")
    else:
        try:
            index=int(input("enter the index number to be deleted :"))-1
            if 0 <= index < len (to_do_list ):
                to_do_list[index]['status']='done'
                print(f"{to_do_list[index]['task']} has been done .")
            else:
                print("invalid task number ")
        except valueError:
                    print("please enter a valid task number ")
           

             




def main():
    while (True):
        print("TO DO LIST APP")
        print("1.ADD A TASKs")
        print("2.VIEW ALL TASKs")
        print("3.REMOVE TASKS")
        print("4.MARK TASK IS COMPLETED OR NOT ")
        print("5.EXIT")

        choice=int(input("enter your choice from (1/5) :"))

        if choice==1:
            add_tasks()
        elif choice==2:
            view_tasks()
        elif choice==3:
            remove_tasks()
        elif choice==4:
            mark_done()
        elif choice==5:
            print("thank you")
        else:
            break
if __name__=="__main__":
    main()


