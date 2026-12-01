import subprocess   #builtin toolbox for terminal commands      (to find it connected to ubutu in vscode left corner there is a small blue colored box is there it says WSL:Ubuntu-24.04 abd in terminalprompt startwith lashmi@hhx)

class Robot:
    def __init__(self,name,battery_level):
        self.name=name
        self.battery_level=battery_level
    def status(self):
        print(f"Value of Robot is {self.name} is {self.battery_level}")
    def charge(self):
        print(f"New battery level is {self.battery_level+10}%")
    def move(self):
        print("Move called")
        subprocess.run('ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear:{x: 2.0},angular: {z: 0.0}}"',shell=True)

    #subprocess-toolbox,  .run-is thetool inside it that runs a command
    #ros2 is the Ros program
    #topic pub means publish or send,message on a topic
    #--once send itjust one time
    #/turtle1/cmd-vel is the message type, like Cstruct for movement
    #inside the double quotes it holdsthe number .linear means go forward at speed 2. angular means turn here it is zero dont turn
    #shell=true means run it like a normal terminalline

    def turn(self):
        print("Turncalled")
        subprocess.run('ros2 topic pub --once /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear:{x: 0.0},angular: {z: 1.5}}"',shell=True)
        
    def battery(self):
        print("battery called")
        print(f"Battery level is {self.battery_level} %")
    def stop(self):
        print("Robot stopped")