from car import  Car
import random


COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10
STARTING_X = 300


class CarManager:

    def __init__(self):
        self.cars = []


    def generate_cars(self):
        random_chance = random.randint(1, 6)
        if random_chance == 1:
            starting_y = self.pick_random_y()
            color = self.pick_random_color()
            car = Car(color, (STARTING_X,starting_y))
            self.cars.append(car)


    def move_cars(self, level):
        move_distance = STARTING_MOVE_DISTANCE + level * MOVE_INCREMENT

        cars_to_remove = []

        for car in self.cars[:]:
            car.move_left(move_distance)
            # Remove car if passed the screen
            if car.xcor() < -320:
                cars_to_remove.append(car)

        for car in cars_to_remove:
            car.hideturtle()
            self.cars.remove(car)

    def pick_random_y(self):
        return random.randint(-250,250)

    def pick_random_color(self):
        return random.choice(COLORS)

    def reset_cars(self):
        for car in self.cars:
            car.hideturtle()
        self.cars.clear()
