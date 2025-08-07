class Node:
    def __init__(self,location,parent=None):
        self.location=location #(x,y) indicate row and col in grid
        self.parent=parent
        
class Graph:
    def __init__(self,maze):
        self.grid=maze.maze
        self.start=maze.startpoint
        self.end=maze.endpoint
        self.lastNode=None
        self.solve()
    def solve(self):
        queue=[Node(self.start)]
        self.visited=[]
        while queue:
            
            popped=queue.pop(0)
            self.visited.append(popped.location)
            print(self.visited)
            if popped.location==self.end:
                self.lastNode=popped
                break
            x,y=popped.location[0],popped.location[1]
            if x-1!=0 and (self.grid[x-1][y]==' 'or self.grid[x-1][y]=='E'):
                if (x-1,y) not in self.visited:
                    queue.append(Node((x-1,y),popped))
            if y-1!=0 and (self.grid[x][y-1]==' ' or self.grid[x][y-1]=='E'):
                if (x,y-1) not in self.visited:
                    queue.append(Node((x,y-1),popped))
            if x+1!=len(self.grid)-1 and (self.grid[x+1][y]==' ' or self.grid[x+1][y]=='E'):
                if (x+1,y) not in self.visited:
                    queue.append(Node((x+1,y),popped))
            if y+1!=len(self.grid[0])-1 and (self.grid[x][y+1]==' ' or self.grid[x][y+1]=='E'):
                if (x,y+1) not in self.visited:
                    queue.append(Node((x,y+1),popped))
            

        
