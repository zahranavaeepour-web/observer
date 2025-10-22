from observer import Component1,Component2
from system1 import System_manager

if __name__ == "__main__":
    system1 =System_manager()
    print(system1.show_status())
    system1.change_status('d')
    print(system1.show_status())
    system1.change_status('a')
    print(system1.show_status())

