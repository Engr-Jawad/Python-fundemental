import sqlite3

conn=sqlite3.connect('youtbe_videos.db')
cursor=conn.cursor()

cursor.execute(''' 
CREATE TABLE IF NOT EXISTS videos(
        id INTEGER PRIMARY KEY ,
        name TEXT NOT NULL,
        time TEXT NOT NULL
)
''')




def list_videos():
    cursor.execute('SELECT * FROM videos')
    for row in cursor.fetchall():
        print(row)

def add_videos(name,time):
    cursor.execute("INSERT INTO videos(name,time) VALUES (?,?)",(name,time))
    conn.commit()

def update_videos(video_id,new_name,new_time):
    cursor.execute("UPDATE videos SET name = ?,time = ? WHERE id = ?",(new_name,new_time,video_id))
    conn.commit()

def delete_videos(video_id):
    cursor.execute("DELETE FROM videos WHERE id = ?",(video_id,))
    conn.commit()

def main():
    while True:
        print("\n YOUTUBE MANAGER WITH DATABASE ")
        print("1.LIST YOUTUBE VIDEOS")
        print("2.addd youtube videos")
        print("3.update youtube videos")
        print("4.deleter youtube videos")
        print("5.exit the app")
        print("chose your option in the above  ")
        choice=input("enter your choice :")

        if choice=='1':
            list_videos()
        elif choice=='2':
            name=input("enter the videos name :")
            time=input("enter the video time :")
            add_videos(name,time)

        elif choice=='3':
            video_id=input("enter the video id to update :")
            name=input("enter the videos name :")
            time=input("enter the video time :")
            update_videos(video_id,name,time)
        elif choice=='4':
            video_id=input("enter the video id to deletd :")
           
            delete_videos(video_id) 

        elif choice=='5':
            break
        else:
            print("invalid choice")
    conn.close()    

if __name__=="__main__":
  main()