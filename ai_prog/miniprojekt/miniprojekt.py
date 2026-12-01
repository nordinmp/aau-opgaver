
import pygame

from classes import City, Point, Pathfinding
from functions import calculate_path, draw_city_map, draw_path, draw_objects, generateCar


def main():
    pygame.init()

    # Set up toggle variables
    TOGGLE_CARS = True
    TOGGLE_USER = True

    toggle_key = 0

    # set up the screen
    screen_size = (1920, 1080)

    screen = pygame.display.set_mode(screen_size)
    trans_screen = pygame.Surface(screen_size, pygame.SRCALPHA)

    # set up the city
    grid_size = (screen_size[0] // 10, screen_size[1] // 10)

    city = City(grid_size[0], grid_size[1])

    city_map = city.generateCity()

    cars = []


    # set up the user points
    pathfinder = Pathfinding(city_map)

    startpoint = Point((10, 45), (0, 255, 255))
    endpoint = Point((45, 20), (255, 255, 0))


    # set up clock to control how fast the car moves
    clock = pygame.time.Clock()
    move_interval = 200 
    move_elapsed = 0

    # dragging varaible to see what point is being dragged
    dragging = None

    run_flag = True

    while run_flag is True:
        path = calculate_path(city_map, pathfinder, startpoint, endpoint)

        draw_city_map(screen, city_map)

        if TOGGLE_USER:
            draw_objects(screen, startpoint, endpoint, cars)
        else:
            draw_objects(screen, None, None, cars)

        if TOGGLE_USER:
            draw_path(screen, trans_screen, path, 200)
        else:
            draw_path(screen, trans_screen, path, 0)

        # switch the lights in the city map
        city.switchLights()

        # control the speed of the car movement
        move_elapsed += clock.tick(60)

        if TOGGLE_CARS:
            if city.countRoads() < 200:
                max_cars = 3
            else:
                roads = city.countRoads()

                max_cars = min(roads // 100, 20)  # Limit the number of cars to a maximum of 20

        if not TOGGLE_CARS:
            max_cars = -1
            cars = []

        # generate cars
        while len(cars) < max_cars:
            car = generateCar(city_map)
            if car is not None:

                cars.append(car)
            else: 
                break

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run_flag = False

            # if check if the left mouse button is being pressed down and the TOGGLE_USER is True
            if (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and TOGGLE_USER):

                # convert mouse coord to grid coord
                grid_x, grid_y = event.pos[0] // 10, event.pos[1] // 10

                # if grid coord are the same as the start or end point, set dragging to that instance
                if (startpoint.x, startpoint.y) == (grid_x, grid_y):
                    dragging = startpoint

                elif (endpoint.x, endpoint.y) == (grid_x, grid_y):
                    dragging = endpoint 

            # if the left mouse button is released, set dragging to None
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                dragging = None

            # if the mouse is moving and there is a point selected
            elif event.type == pygame.MOUSEMOTION and dragging is not None:

                # uodate grid coords to mouse coords
                grid_x, grid_y = event.pos[0] // 10, event.pos[1] // 10

                # update pos of the dragged point
                dragging.update_position((grid_x, grid_y))

            # if the user pressed the keys
            elif event.type == pygame.KEYDOWN:
                # reset the city map and cars
                if event.key == pygame.K_r:
                    # regenerate grid
                    city_map = city.generateCity()

                    cars = [] # reset cars

                # toggle the user points and cars
                if event.key == pygame.K_u:
                    match toggle_key:
                        case 0:
                            TOGGLE_USER = not TOGGLE_USER
                            toggle_key = 1
                            print("TOGGLE_USER:", TOGGLE_USER, "TOGGLE_CARS:", TOGGLE_CARS)

                        case 1:
                            TOGGLE_CARS = not TOGGLE_CARS
                            toggle_key = 0
                            print("TOGGLE_USER:", TOGGLE_USER, "TOGGLE_CARS:", TOGGLE_CARS)
                            

        # move the car if the time waited is greater than the move interval
        while move_elapsed >= move_interval:
            move_elapsed -= move_interval

            # if the car cant move, break
            for car in cars:
                if not car.move():
                    move_elapsed = 0

                    cars.remove(car) # remove the car from the list if it has reached its destination


        pygame.display.flip() # Refresh the screen so drawing appears

if __name__ == "__main__":
    main()
