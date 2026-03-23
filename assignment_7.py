import random

class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, speed_change):
        new_speed = self.current_speed + speed_change
        if new_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed
        elif new_speed < 0:
            self.current_speed = 0
        else:
            self.current_speed = new_speed

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours

def main():
    test_car = Car("ABC-123", 142)
    test_car.accelerate(30)
    test_car.accelerate(70)
    test_car.accelerate(50)
    test_car.accelerate(-200)

    cars = []
    for i in range(1, 11):
        cars.append(Car(f"ABC-{i}", random.randint(150, 200)))

    race_on = True
    hours_elapsed = 0
    while race_on:
        hours_elapsed += 1
        for car in cars:
            car.accelerate(random.randint(-10, 15))
            car.drive(1)
            if car.travelled_distance >= 10000:
                race_on = False

    print(f"{'Registration':<15} | {'Max Speed':<12} | {'Final Speed':<12} | {'Distance (km)':<15}")
    print("-" * 65)
    for car in cars:
        print(f"{car.registration_number:<15} | {car.maximum_speed:<12} | {car.current_speed:<12} | {car.travelled_distance:<15.1f}")

if __name__ == "__main__":
    main()
