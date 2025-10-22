from observer import Component1,Component2
from decorator_sys import notify

class System_manager:
    observers = [Component1,Component2]
    status_dic ={'a' : 'active', 'd': 'deactive', 's' :'standby'}
    def __init__(self):
        self.status = 'active'
    def show_status(self):
        return self.status
    @notify(message = 'System status change!')
    def change_status(self,s):
        self.status = self.status_dic[s]
       # return self.status