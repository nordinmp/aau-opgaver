import random
import pygame

class City:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def generateCity(self):
        # Generate a city map with the size width x height

        self.cityMap = []

        # make the map empty array
        for y in range(self.height):
            row = []
            for x in range(self.width):
                row.append(".")
            self.cityMap.append(row)

        # Place a starting intersection in the upper third of the map
        currX = self.width // 3 
        currY = self.height // 3
        self.cityMap[currY][currX] = '+'

        # Generate roads in all directions
        self.newRoad((currX,currY),'u')
        self.newRoad((currX,currY),'d')
        self.newRoad((currX,currY),'l')
        self.newRoad((currX,currY),'r')


        return self.cityMap

    def newRoad(self,currentPosition, direction):

        # print("New road at: ", currentPosition, " in direction: ", direction)


        # Generate a new road in all directions 

        if direction == 'u':
            dir = (0,-1)
            directionChar = '|'
        elif direction == 'd':
            dir = (0,1)
            directionChar = '|'
        elif direction == 'l':
            dir = (-1,0)
            directionChar = '-'
        else:
            dir = (1,0)
            directionChar = '-'

        # Create a road of a constant length
        randRoad = 5

        for index in range(1,randRoad):
            currX = index * dir[0] + currentPosition[0]
            currY = index * dir[1] + currentPosition[1]

            # If we are outside the width of the map, simply return
            if currX >= self.width or currX <0 or currY >= self.height or currY < 0:
                return

            if self.cityMap[currY][currX] == '.':
                self.cityMap[currY][currX] = directionChar
            
        # Move to the next spot
        currX = currentPosition[0] + dir[0] * (randRoad)
        currY = currentPosition[1] + dir[1] * (randRoad)
        if currX >= self.width or currX < 0 or currY >= self.height or currY < 0:
                return

        # Call newIntersection to determine whether we should create a new intersection or not.
        if self.cityMap[currY][currX] == '.':
            self.newIntersection((currX,currY),direction)

    def newIntersection(self, currentPosition, direction):
        # Create a new intersection, or continue or stop

        # print("New intersection at: ", currentPosition, " in direction: ", direction)

        prob = random.randint(1,10)

        currX = currentPosition[0]
        currY = currentPosition[1]

        # 50% probability of a new intersection, 20% probabiloity of a straight road, 30% probability that the road just ends
        if prob < 6:

            inter_prob = random.randint(1,5)
            # New intersection
            if inter_prob == 1:
                self.cityMap[currY][currX] = '+'
            elif inter_prob == 2:
                self.cityMap[currY][currX] = 'x'
            else:
                self.cityMap[currY][currX] = 'o'

            # start a road in every direction except where we came from
            if (direction != 'u'):
                self.newRoad((currX,currY),'u')
            if (direction != 'd'):
                self.newRoad((currX,currY),'d')
            if (direction != 'l'):
                self.newRoad((currX,currY),'l')
            if (direction != 'r'):
                self.newRoad((currX,currY),'r')
        
        elif prob > 8:
            # Keep going
            if direction == 'u' or direction == 'd':
                self.cityMap[currentPosition[1]][currentPosition[0]] = '|'
            else:
                self.cityMap[currentPosition[1]][currentPosition[0]] = '-'

            self.newRoad((currX,currY),direction)
        else:
            # else - blank - stop
            self.cityMap[currentPosition[1]][currentPosition[0]] = 'b'

    def countRoads(self):
        # Count the number of roads in the city map
        count = 0
        for row in self.cityMap:
            for cell in row:
                if cell in ("|", "-", "+", "x", "o", "b"):
                    count += 1
        return count

    def switchLights(self):
        prob = random.randint(1,10)

        # Switch the lights at intersections

        # if the probability is less than 2, switch the lights
        if prob < 2:
            intersections = [
                (y, x)
                for y, row in enumerate(self.cityMap)
                for x, cell in enumerate(row)
                if cell in ('+', 'x')
            ]
            if intersections:
                y, x = random.choice(intersections)
                self.cityMap[y][x] = 'x' if self.cityMap[y][x] == '+' else '+'


class Point:
    def __init__(self, coord, color):
        self.x, self.y = coord
        self.color = color

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.x * 10 + 5, self.y * 10 + 5), 5)
        #pygame.draw.rect(screen, self.color, (self.x * 10, self.y * 10, 10, 10))

    def update_position(self, new_coord):
        self.x, self.y = new_coord


class Pathfinding:
    def __init__(self, grid):
        self.grid = grid

    def _get_neighbors(self, grid, current):
        # get the neighboring grid posistions
        x, y = current
        neighbors = []

        # go through each direction
        for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
            next_x = x + dx
            next_y = y + dy

            # Check that the neighbor is inside the grid.
            if 0 <= next_y < len(grid) and 0 <= next_x < len(grid[0]):
                neighbors.append((next_x, next_y))

        return neighbors

    def _terrain_cost(self, grid, position):
        # return the cost for each terrain type
        x, y = position
        costs = {
            ".": 10,
            "1": 3,
            "-": 1,
            "|": 1,
            "+": 1,
            "o": 1,
            "x": 3,
            "b": 1,
        }
        return costs[grid[y][x]]
    

    def _heuristic(self, a, b):
        # Manhattan distance on a square grid

        # calculate the distance when you can only move in 4 directions (up, down, left, right)
        
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    # check if pos is inside the grid
    def is_inside(self,position, width, height):
        x, y = position
        return 0 <= x < width and 0 <= y < height

    def pathfinding(self, grid, start, end):
        # check if te grid  is empty
        if not grid or not grid[0]:
            return []

        width = len(grid[0])
        height = len(grid)
        start_point = start
        end_point = end


        # return if the positions are not in the grid
        if not self.is_inside(start_point, width, height) or not self.is_inside(end_point, width, height):
            return []


        # append the start position to the frontier with the lowest cost
        frontier = []
        frontier.append([self._heuristic(start_point, end_point), 0, start_point])

        # create a dictionary to keep track of the path and the cost so far
        came_from = {start_point: None}
        cost_so_far = {start_point: 0}

        # while there a still something in the frontier, keep searching for the best path
        while frontier:

            # sort the frontier based on the lowest cost
            frontier.sort(key=lambda item: item[0]) # small anonymous function 
            best = frontier.pop(0)

            # add the best position to the path and update the cost so far
            current_cost = best[1]
            current = best[2]

            # if the current pos is the end pos, break the loop
            if current == end_point:
                break

            # if the current cost is not the same as the cost so far, continue to the next iteration
            # this means that we have already found a better path to this position, so we can skip it
            if current_cost != cost_so_far[current]:
                continue

            # get all neighbors current cost
            for next_position in self._get_neighbors(grid, current):
                # find the cost for this neighbor
                new_cost = current_cost + self._terrain_cost(grid, next_position)

                # if the neighbor is not in the cost so for or the new cost is less than the cost so far
                if next_position not in cost_so_far or new_cost < cost_so_far[next_position]:
                    cost_so_far[next_position] = new_cost # update the cost so far for this neighbor

                    priority = new_cost + self._heuristic(next_position, end_point) # calculate the priority for this neighbor

                    frontier.append([priority, new_cost, next_position]) # add the neighbor to the frontier with the new cost and priority

                    came_from[next_position] = current # update the path for this neighbor

        # if the end position is not in the came_from dictionary, return an empty path
        if end_point not in came_from:
            return []

        path = []
        current = end_point
        # reconstruct the path
        while current is not None:
            path.append(current)
            current = came_from[current]

        # return the reversed path
        return path[::-1]

class Car(Point):
    def __init__(self, coord, color, city_map):
        super().__init__(coord, color)
        self.city_map = city_map
        self.pathfinder = Pathfinding(city_map)
        self.destination = None
        self.coord = coord
        self.path = []
        self.path_index = 0

    def set_destination(self, coord):
        self.destination = coord

        # get the path from the current pos, to the destination pos
        self.path = self.pathfinder.pathfinding(
            self.city_map, 
            (self.x, self.y),
            self.destination
        )
        
        self.path_index = 0

        # print("Car created at: ", self.coord, " with destination: ", self.destination, " and path: ", self.path)

    def move(self):
        # check if the car is at the end, return if so
        if self.path_index + 1 >= len(self.path):
            return False

        # move to the next index in path
        self.path_index += 1
        self.coord = self.path[self.path_index]
        self.update_position(self.coord)

        return True