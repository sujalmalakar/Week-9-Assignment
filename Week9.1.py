import random
class Car:

    #1
    def __init__(self, reg_num, max_speed, current_speed = 0, travelled_distance = 0):
        self.reg_num = reg_num
        self.max_speed = max_speed
        self.current_speed = current_speed
        self.travelled_distance = travelled_distance

    #2
    def accelerate(self, change_of_speed):
        self.current_speed += change_of_speed
        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed

        if self.current_speed < 0:
            self.current_speed = 0

    #3
    def drive(self, number_of_hours):
        self.travelled_distance += number_of_hours * self.current_speed

#1
new_car = Car("ABC-123", 142)
print(new_car.reg_num)
print(new_car.max_speed)
print(new_car.current_speed)
print(new_car.travelled_distance)

#2
new_car.accelerate(30)
new_car.accelerate(70)
new_car.accelerate(50)
print(f"current speed of the car = {new_car.current_speed} km/h")

new_car.accelerate(-200)
print(f"current speed of the car = {new_car.current_speed} km/h")

new_car.accelerate(150)
print(f"current speed of the car = {new_car.current_speed} km/h")
new_car.drive(1.6)
print(f"The car has travelled {new_car.travelled_distance}km")


#4.
car_number = []
for i in range(1, 11):
    max_speed = random.randint(100, 200)

    reg_num = f"ABC-{i}"
    car_number.append(Car(reg_num, max_speed))

race_over = False
while not race_over:
    for car in car_number:
        change_of_speed = random.randint(-10, 15)
        car.accelerate(change_of_speed)
        car.drive(1)

        if car.travelled_distance >=10000:
            race_over = True
            break

    if race_over:
        break


print("\n" + "=" * 75)
print(f"{'Registration':<15}{'Max Speed (km/h)':<20}{'Current speed (km/h)':<20}{'Distance (km)':<20}")
print("=" * 75)

for car in car_number:
    print(f"{car.reg_num:<20}{car.max_speed:<20}{car.current_speed:<20}{car.travelled_distance:<20}")


