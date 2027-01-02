"""shape module. Contains classes Shapes, Square and Circle."""

class Shape: # Class defined by class keyword.
  """Shape class: has method move."""
  def __init__(self, x, y): # The instance initializer __init__.
    self.x = x
    self.y = y
  def move(self, deltaX, deltaY): # Method defined by using the def keyword.
    self.x = self.x + deltaX
    self.y = self.y + deltaY

class Square(Shape):
    """Square Class: inherits from Shape."""
    def __init__(self, side = 1, x = 0, y = 0):
      Shape.__init__(self, x, y)
      self.side = side

class Circle(Shape): # Class Circle inherits from class Shape.
      """Circle Class: inherits from Shape and has method area."""
      pi = 3.14159 # pi is a class variable, readable by all instances of the class.
      def __init__(self, r = 1, x = 0, y = 0):
        Shape.__init__(self, x, y) # Subclass calls the initializer of its base class.
        self.radius = r
      def area(self):
        """Circle are method: returns the area of the circle."""
        return self.radius * self.radius * self.pi
      def __str__(self): # The __str__ method (used by the print function).
        return f"Circle of radius {self.radius} at ({self.x}, {self.y})"