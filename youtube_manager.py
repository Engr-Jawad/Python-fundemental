import json
def load_data(): 
     try:
        with open('jawad.txt','r') as file:
            test = json.load(file)
            return test
     except FileNotFoundError:
            return []


def save_data_helper(videos):
    with open('jawad.txt','w') as file:
        json.dump(videos,file)


def list_youtube_video(videos):
    print("\n")
    print("*" * 20)
    for index,video in enumerate(videos,start=1):
        # print(f"{index}.{video['name']},duration:{video['time']}")
        print(f"{index}, {video}")
        

    print("\n")
    print("*" * 20)


def add_youtube_video(videos):
    name=input("enter video name :")
    time=input("enter video time :")
    videos.append({'name ': name,'time ':time})
    save_data_helper(videos)


def update_youtube_videos(videos):
    list_youtube_videos(videos)
    index=int(input("enter the video number to update :"))
    if (1 <= index <=len(videos)):
       name= input("enter the new video name:")
       time=input("enter the new video time :")
       videos[index-1]={'name ':name,'time':time}
       save_data_helper(videos)
    else:
        print("invalid index selected ")


def delete_youtube_video(videos):
    list_youtube_video(videos)
    index=int(input("enter the video number to be deleted"))
    if 1 <= index <= len(videos):
       del videos[index-1]
       save_data_helper(videos)
    else:
       print("invalid index selected")

       
def main():

    videos=load_data()
    while True:
            print("\n youtube video manager")
            print("1.list of the youtube video")
            print("2.add a youtube videos ")
            print("3.update a  youtube videos")
            print("4.deletea a youtube vidieo ")
            print("5.exit ")
            print(" chose your option ")
            choice=input("enter your choice :")
            # print(videos)

            match choice:
                case '1':
                    list_youtube_video(videos)

                case '2':
                    add_youtube_video(videos)

                case '3':
                    update_youtube_videos(videos)

                case '4':
                    delete_youtube_video(videos)

                case '5':
                    break

                case _:

                    print("invalid choice")
if __name__=="__main__":
    main()
