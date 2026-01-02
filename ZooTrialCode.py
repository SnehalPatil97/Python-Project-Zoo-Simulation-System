# ======================================
# Base Animal Class
# ======================================

class Animal:
    # Constructor method that runs when an Animal object is created
    def __init__ (self, name, age):
        self.name = name        # Store the animal's name
        self.age = age          # Store the animal's age
        self.energy = 50        # Set starting energy level for all animals

    # Method that defines how an animal eats
    def eat(self):
        # Increase energy but do not exceed 100
        self.energy = min(100, self.energy + 10)
        # Print the eating action and current energy
        print(f"{self.name} eats food. Energy = {self.energy}")

    # Method that defines how an animal sleeps
    def sleep(self):
        # Increase energy when sleeping, max 100
        self.energy = min(100, self.energy + 20)
        # Print sleeping action
        print(f"{self.name} sleeps. Energy = {self.energy}")

    # Method for animal interaction (default behavior)
    def interact(self, other):
        # Print a basic interaction
        print(f"{self.name} observes {other.name}")

    # Method to check if the animal is still alive
    def is_alive(self):
        # Animal is alive if energy is greater than 0
        return self.energy > 0


# ======================================
# Herbivore Class (inherits Animal)
# ======================================

class Herbivore(Animal):
    # Override the eat method for herbivores
    def eat(self):
        # Herbivores gain more energy from plants
        self.energy = min(100, self.energy + 15)
        # Print herbivore eating action
        print(f"{self.name} eats plants. Energy = {self.energy}")


# ======================================
# Carnivore Class (inherits Animal)
# ======================================

class Carnivore(Animal):
    # Override the eat method for carnivores
    def eat(self):
        # Carnivores gain more energy from meat
        self.energy = min(100, self.energy + 20)
        # Print carnivore eating action
        print(f"{self.name} eats meat. Energy = {self.energy}")

    # Method for hunting herbivores
    def hunt(self, prey):
        # Check if the prey is still alive
        if prey.is_alive():
            prey.energy -= 15              # Reduce prey energy
            self.energy = min(100, self.energy + 15)  # Increase hunter energy
            print(f"{self.name} hunts {prey.name}")
        else:
            # If prey has no energy
            print(f"{self.name} finds no prey to hunt")

# ======================================
# Concrete Animal Species
# ======================================

class Lion(Carnivore):
    # Override interaction behavior for lion
    def interact(self, other):
        # Lion hunts if the other animal is a herbivore
        if isinstance(other, Herbivore):
            self.hunt(other)


class Elephant(Herbivore):
    # Override interaction behavior for elephant
    def interact(self, other):
        # Elephant plays with other animals
        print(f"{self.name} plays with {other.name}")
        self.energy -= 5  # Playing costs energy


class Monkey(Herbivore):
    # Override interaction behavior for monkey
    def interact(self, other):
        # Monkey jumps around playfully
        print(f"{self.name} jumps around near {other.name}")
        self.energy -= 3  # Jumping costs energy


# ======================================
# Visitor Class
# ======================================

class Visitor:
    # Constructor for Visitor
    def __init__ (self, name):
        self.name = name  # Store visitor's name

    # Method for feeding animals
    def feed(self, animal):
        # Print feeding action
        print(f"{self.name} feeds {animal.name}")
        animal.eat()  # Call the animal's eat method


# ======================================
# Zoo Simulation Class (Simulation Logic)
# ======================================

class ZooSimulation:
    # Constructor for ZooSimulation
    def __init__(self, animals, visitor):
        self.animals = animals  # List of animal objects
        self.visitor = visitor  # Visitor object
        self.day = 1            # Start at day 1

    # Method to simulate one full day
    def simulate_day(self):
        # Print day header
        print(f"\n Day {self.day} at the Zoo ")

        # Visitor feeds animals
        print("\nVisitor Feeding:")
        for animal in self.animals:     # Loop through animals
            self.visitor.feed(animal)   # Feed each animal

        # Animals interact with each other
        print("\nAnimal Interactions:")
        for i in range(len(self.animals)):
            for j in range(i + 1, len(self.animals)):
                self.animals[i].interact(self.animals[j])

        # Animals sleep at night
        print("\nNight Time:")
        for animal in self.animals:
            animal.sleep()

        # Remove animals that have no energy left
        self.animals = [a for a in self.animals if a.is_alive()]

        # Move to the next day
        self.day += 1

    # Method to run simulation for multiple days
    def run(self, days):
        for _ in range(days):
            self.simulate_day()


# ======================================
# Program Execution (Main Section)
# ======================================

if __name__ == "__main__":
    # Create animal objects
    lion = Lion("Sion", 5)
    elephant = Elephant("Jumbo", 10)
    monkey = Monkey("John", 3)

    # Create a visitor object
    visitor = Visitor("Sara")

    # Create a zoo simulation object
    zoo = ZooSimulation(
        animals=[lion, elephant, monkey],
        visitor=visitor
    )

    # Run the zoo simulation for Two days
    zoo.run(days=2)
