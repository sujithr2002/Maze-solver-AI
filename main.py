from turtle import Screen
from maze import Maze
from graph import Graph


screen=Screen()
screen.bgcolor('black')
screen.setup(height=700,width=700)
screen.tracer(0)

maze=Maze()
screen.tracer(1)
graph=Graph(maze)
last_node=graph.lastNode
locations=[]
while last_node:
    locations.append(last_node.location)
    last_node=last_node.parent
print(locations)
maze.colorPath(locations)

screen.exitonclick()