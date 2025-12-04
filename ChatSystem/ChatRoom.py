from datetime import datetime
class User:
    def __init__(self,username,user_id):
        self.username = username
        self.user_id = user_id

    def __str__(self):
        return self.username
    
class Message:
    def __init__(self,sender,content,timestamp = None):
        self.sender = sender
        self.content = content
        self.timestamp = timestamp or datetime.now()

    def __str__(self):
        return f'[{self.timestamp.strftime("%Y-%m-%d %H:%M:%S")} | {self.sender}: {self.content}]'
    
class ChatRoom:
    def __init__(self,room_name):
        self.room_name = room_name
        self.participants = []
        self.messages = []

    def join_room(self,user):
        if user not in self.participants:
            self.participants.append(user)
            print(f'{user} joined\n')
        else:
            print(f'{user} is already in the {self.room_name}')
        
    def leave_room(self,user):
        if user in self.participants:
            self.participants.remove(user)
            print(f'{user} left the {self.room_name}')
        else:
            print(f'{user} is not in this room ')

    def send_message(self,sender,text):
        if sender not in self.participants:
            print(f'{sender} Must join the room to send the message')
            return
        if not isinstance(text,str) or not text.strip():
            print('Cannot Send Empty Message')
            return 
        msg = Message(sender,text)
        self.messages.append(msg)
        print(msg)

    def display_history(self):
        print(f'----- Chat History of {self.room_name} -----')
        for i in self.messages:
            print(i)


chatroom_name = ChatRoom("Cricket")

user1 = User("Virat Kohli",18)
user2 = User("Rohit Sharma",45)
user3 = User("M.S. Dhoni",7)
user4 = User("Gautam Gambhir",97)
user5 = User("Raina",97)

chatroom_name.join_room(user1)
chatroom_name.join_room(user2)
chatroom_name.join_room(user3)
chatroom_name.join_room(user4)

chatroom_name.send_message(user1,"Hello Everyone!")
chatroom_name.send_message(user2,"Hi Virat, long time")
chatroom_name.send_message(user3,"Nice Century Cheeku! ")
chatroom_name.send_message(user4,"I too have Centuries MS ")
chatroom_name.send_message(user5,"Iam  ")

chatroom_name.leave_room(user4)

chatroom_name.send_message(user3,"Okay Gambhir")

chatroom_name.display_history()
